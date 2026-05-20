import faiss
import pickle
import numpy as np 

def store_in_faiss(segments):
    embeddings=np.array([s["embedding"] for s in segments]).astype("float32")
    dimension=embeddings.shape[1]
    current_index=faiss.IndexFlatL2(dimension)
    current_index.add(embeddings)

    with open("segments.pkl", "wb") as f:
        pickle.dump(segments, f)

    faiss.write_index(current_index, "index.faiss")



def search_faiss(query_embedding, k=5):

    index = faiss.read_index("index.faiss")
    
    with open("segments.pkl", "rb") as f:
        segments = pickle.load(f)

    query = np.array([query_embedding]).astype("float32")

    distances, indices = index.search(query, k)

    results = [segments[i] for i in indices[0]]

    return results