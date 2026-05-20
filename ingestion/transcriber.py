import whisper

def transcribe_video(file_path: str):
    
    model=whisper.load_model("base")
    
    result = []

    transcription=model.transcribe(file_path)

    for segment in transcription["segments"]:
        result.append({
            "start": segment['start'],
            "end": segment['end'],
            "text": segment['text']
        })
    return result