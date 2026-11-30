#Demonstration: Deploying RAG App with Streamlit : Context Retrieval and Utils retrieve.py

import os
import json
import numpy as np
import faiss
from google import genai


#Vectore Store FAISS - Index and Meta data info
def get_index_and_metadata(persist_dir: str,  collection_name: str,  api_key: str):
    
    """Load FAISS index and metadata from disk."""
    index_path = os.path.join(persist_dir, f"{collection_name}_index.faiss")
    metadata_path = os.path.join(persist_dir, f"{collection_name}_metadata.json")

    if not os.path.exists(index_path) or not os.path.exists(metadata_path):
        raise ValueError(f"Index or metadata not found for collection '{collection_name}'. Run ingestion first.")

    index = faiss.read_index(index_path)
    with open(metadata_path, "r") as f:
        metadatas = json.load(f)

    return index, metadatas, api_key


# Query Embedding fn

def get_query_embedding(query: str, api_key: str, model: str = "gemini-embedding-001") -> np.ndarray:
    
    
    """Get embeddings from Gemini API for a batch of texts."""

    if not query:
        return np.empty((0, 0), dtype=np.float32)

    client = genai.Client(api_key=api_key)
    # Wrapping each text in its own list ensures each item in the batch gets its own embedding
    contents = [[text] for text in query]
    response = client.models.embed_content( model=model,
                                            contents=contents, )
    embeddings = np.array(
                            [item.values for item in response.embeddings],
                            dtype=np.float32,   )
    return embeddings


#Retriever Fn

def retrieve(index, metadatas, query: str, api_key: str, k: int = 4):
    
    """Retrieve top-k relevant chunks using FAISS similarity search."""
    
    # Get query embedding
    query_embedding = get_query_embedding(query, api_key)

    # Search FAISS index
    distances, indices = index.search(query_embedding, k)

    contexts = []
    for idx in indices[0]:
        if idx < len(metadatas):
            m = metadatas[idx]
            chunk_text = m.get('text', '')
            tag = f"[{m.get('source','unknown')}:{m.get('chunk_id','n/a')}]"
            contexts.append(f"{tag}\n{chunk_text}")

    return contexts