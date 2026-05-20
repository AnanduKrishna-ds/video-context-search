from ingestion.frame_extractor import frame_extraction
from ingestion.scene_filter import frame_filter
from ingestion.frame_captioner import frame_description
from ingestion.aligner import merge_caption
from ingestion.transcriber import transcribe_video
from search.vector_store import store_in_faiss
from search.retriever import retrieve
from search.embedder import embed_segments
from summarizer.groq_client import answer_generate
from fastapi import APIRouter, UploadFile, File
from ingestion.youtube_loader import video_download
from fastapi.responses import FileResponse
import shutil
import os

router = APIRouter()

@router.post("/upload")
async def upload(file: UploadFile = File(...)):
    video_path = f"uploaded_videos/{file.filename}"
    os.makedirs("uploaded_videos", exist_ok=True)
    with open(video_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    segments = transcribe_video(video_path)  
    frame_data=frame_extraction(video_path)
    filtered_frame=frame_filter(frame_data)
    description_frame=frame_description(filtered_frame)
    segments=merge_caption(segments,description_frame)
    segments = embed_segments(segments)
    store_in_faiss(segments)
    return {"status": "success", "filename": file.filename, "message": "Video processed and stored successfully"}

@router.get("/search")
def search(user_querry: str):
    results = retrieve(user_querry)
    answer = answer_generate(user_querry, results)
    return {
        "answer": answer,
        "timestamps": [
            {
                "start": r["start"], 
                "end": r["end"], 
                "text": r["text"],
                "captions": r.get("captions", [])
            } 
            for r in results
            ]
        }


@router.post("/upload-url")
async def upload_url(url:str):
    video_path=video_download(url)
    segments = transcribe_video(video_path)  
    frame_data=frame_extraction(video_path)
    filtered_frame=frame_filter(frame_data)
    description_frame=frame_description(filtered_frame)
    segments=merge_caption(segments,description_frame)
    segments = embed_segments(segments)
    store_in_faiss(segments)
    return {"status": "success", "filename": os.path.basename(video_path)}



@router.get("/video/{filename}")
def get_video(filename: str):
    video_path = f"uploaded_videos/{filename}"
    return FileResponse(video_path, media_type="video/mp4")