import numpy as np
from sentence_transformers import SentenceTransformer
from search.vector_store import search_faiss

def retrieve(query: str):
    
    model = SentenceTransformer("all-MiniLM-L6-v2")

    query_embedding=model.encode(query)

    results=search_faiss(query_embedding)

    return results
