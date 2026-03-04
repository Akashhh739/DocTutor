from typing import List
import numpy as np
from sentence_transformers import SentenceTransformer

# Load the sentence transformer model globally to avoid reloading
# all-MiniLM-L6-v2 is fast and effective for semantic search
try:
    model = SentenceTransformer("all-MiniLM-L6-v2")
except Exception as e:
    print(f"Failed to load sentence-transformers model: {e}")
    model = None

def generate_embeddings(chunks: List[str]) -> np.ndarray:
    """
    Generate vector embeddings for a list of text chunks.
    
    Args:
        chunks (List[str]): Text segments to embed.
        
    Returns:
        np.ndarray: A 2D numpy array of embeddings.
    """
    if not model or not chunks:
        return np.array([])
        
    embeddings = model.encode(chunks, show_progress_bar=False)
    return np.array(embeddings).astype("float32")

def embed_query(query: str) -> np.ndarray:
    """
    Generate a vector embedding for a single search query.
    
    Args:
        query (str): The search text.
        
    Returns:
        np.ndarray: A 1D numpy array representing the query embedding.
    """
    if not model:
        return np.array([])
        
    embedding = model.encode(query, show_progress_bar=False)
    return np.array(embedding).astype("float32")
