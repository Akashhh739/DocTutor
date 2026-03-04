import os
import json
import faiss
import numpy as np
from typing import List, Tuple

class VectorStore:
    def __init__(self, index_path: str = "models/faiss_index", dimension: int = 384):
        """
        Initialize the FAISS Vector Database to store and retrieve document chunks.
        Dimension defaults to 384 (output size of all-MiniLM-L6-v2).
        """
        self.index_path = index_path
        self.dimension = dimension
        
        self.index_file = os.path.join(index_path, "index.faiss")
        self.metadata_file = os.path.join(index_path, "chunks.json")
        
        # Ensure directories exist
        os.makedirs(index_path, exist_ok=True)
        
        self.index = None
        self.chunks = []
        self._load_or_create()
        
    def _load_or_create(self):
        """Loads existing index if available, otherwise creates a new Flat L2 index."""
        if os.path.exists(self.index_file) and os.path.exists(self.metadata_file):
            print(f"Loading existing FAISS index from {self.index_path}")
            self.index = faiss.read_index(self.index_file)
            with open(self.metadata_file, 'r', encoding='utf-8') as f:
                self.chunks = json.load(f)
        else:
            print("Creating new FAISS index...")
            # Using L2 distance for similarity 
            self.index = faiss.IndexFlatL2(self.dimension)
            self.chunks = []
            
    def add_documents(self, chunks: List[str], embeddings: np.ndarray):
        """
        Add text chunks and their corresponding embeddings to the index.
        """
        if len(chunks) != len(embeddings):
            raise ValueError("Number of chunks must match number of embeddings.")
            
        if len(chunks) == 0:
            return
            
        # Add vectors to FAISS
        self.index.add(embeddings)
        
        # Store corresponding text metadata
        self.chunks.extend(chunks)
        
    def search(self, query_embedding: np.ndarray, top_k: int = 3) -> List[Tuple[float, str]]:
        """
        Find the most similar chunks to a given query.
        
        Args:
            query_embedding: 1D numpy array of the query.
            top_k: Number of results to return.
            
        Returns:
            List of tuples: (distance_score, chunk_text)
        """
        if self.index.ntotal == 0:
            return []
            
        # FAISS expects 2D array for search
        query_vector = np.array([query_embedding]).astype('float32')
        
        # Perform search
        distances, indices = self.index.search(query_vector, min(top_k, self.index.ntotal))
        
        results = []
        for j, i in enumerate(indices[0]):
            if i != -1 and i < len(self.chunks):
                results.append((float(distances[0][j]), self.chunks[i]))
                
        return results
        
    def save(self):
        """Persist the index and chunks to disk."""
        print(f"Saving FAISS index ({self.index.ntotal} vectors) to {self.index_path}")
        faiss.write_index(self.index, self.index_file)
        
        with open(self.metadata_file, 'w', encoding='utf-8') as f:
            json.dump(self.chunks, f, ensure_ascii=False, indent=2)
