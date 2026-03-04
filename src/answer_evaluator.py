import numpy as np
from src.embeddings import embed_query

def compute_cosine_similarity(vec1: np.ndarray, vec2: np.ndarray) -> float:
    """Calculate cosine similarity between two 1D vectors."""
    norm1 = np.linalg.norm(vec1)
    norm2 = np.linalg.norm(vec2)
    if norm1 == 0 or norm2 == 0:
        return 0.0
    return float(np.dot(vec1, vec2) / (norm1 * norm2))

def evaluate_answer(student_answer: str, reference_context: str) -> float:
    """
    Evaluates student answer by comparing its semantic embedding 
    against the reference context embedding.
    
    Args:
        student_answer: Text provided by the student.
        reference_context: The text chunk from the document.
        
    Returns:
        float: Similarity score between 0.0 (completely dissimilar) and 1.0 (identical meaning).
    """
    # Generate embeddings for both strings
    answer_emb = embed_query(student_answer)
    context_emb = embed_query(reference_context)
    
    # Calculate similarity
    similarity = compute_cosine_similarity(answer_emb, context_emb)
    
    # Clip to [0, 1] range to avoid floating point precision issues
    return max(0.0, min(1.0, similarity))
