import os
from src.pdf_loader import load_pdf
from src.text_processing import clean_and_segment_text, chunk_text
from src.embeddings import generate_embeddings
from src.vector_store import VectorStore
from src.question_generator import generate_question, generate_feedback
from src.answer_evaluator import evaluate_answer

class TutorEngine:
    def __init__(self, data_dir: str = "data", index_dir: str = "models/faiss_index"):
        self.data_dir = data_dir
        self.vector_store = VectorStore(index_path=index_dir)
        
    def ingest_document(self, filename: str):
        """Pipeline to load, process, embed, and index a document."""
        file_path = os.path.join(self.data_dir, filename)
        
        print(f"\n--- Ingesting {filename} ---")
        print("Loading PDF text...")
        raw_text = load_pdf(file_path)
        
        print("Cleaning and segmenting text...")
        sentences = clean_and_segment_text(raw_text)
        
        print("Chunking text...")
        chunks = chunk_text(sentences, chunk_size=500, overlap=50)
        
        print(f"Generating embeddings for {len(chunks)} chunks...")
        embeddings = generate_embeddings(chunks)
        
        print("Storing in FAISS vector database...")
        self.vector_store.add_documents(chunks, embeddings)
        self.vector_store.save()
        
        print("Ingestion complete!\n")
        
    def start_tutoring_session(self):
        """Interactive loop: generate questions, evaluate answers, give feedback."""
        if not self.vector_store.chunks:
            print("No documents indexed. Please ingest a PDF first.")
            return False
            
        print("\n" + "="*40)
        print(" Starting Tutoring Session ".center(40, '='))
        print("="*40)
        
        import random
        # Pick a random chunk that has enough content to be testable
        valid_chunks = [c for c in self.vector_store.chunks if len(c) > 200]
        if not valid_chunks:
            valid_chunks = self.vector_store.chunks
             
        context_chunk = random.choice(valid_chunks)
        
        print("\n[AI]: Generating a question from the text...")
        question = generate_question(context_chunk)
        
        print(f"\n🧠 Question:\n{question}")
        print("\nType your answer (or 'quit' to exit):")
        student_answer = input("> ")
        
        if student_answer.lower() in ('quit', 'exit', 'q'):
            print("Ending session.")
            return False
            
        print("\n[AI]: Evaluating your answer...")
        # Evaluate student answer against the exact context chunk used to generate the question
        score = evaluate_answer(student_answer, context_chunk)
        
        print("[AI]: Formulating feedback...")
        feedback = generate_feedback(question, student_answer, context_chunk, score)
        
        print(f"\n📊 Evaluation Score (0.0 - 1.0): {score:.2f}")
        print(f"📝 Feedback:\n{feedback}\n")
        
        return True
