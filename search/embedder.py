from sentence_transformers import SentenceTransformer

def embed_segments(segments):        
    model = SentenceTransformer("all-MiniLM-L6-v2")
    
    for segment in segments:
        text=segment["text"]
        if "captions" in segment:
            text=text+" "+" ".join(segment["captions"])
        segment["embedding"] = model.encode(text)
    
    return segments                 