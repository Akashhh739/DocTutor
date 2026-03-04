import os
import shutil
import random
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from src.tutor_engine import TutorEngine
from src.question_generator import generate_question, generate_feedback
from src.answer_evaluator import evaluate_answer

app = FastAPI(title="AI PDF Tutor API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

os.makedirs("static", exist_ok=True)
os.makedirs("data", exist_ok=True)
app.mount("/static", StaticFiles(directory="static"), name="static")

engine = TutorEngine()

class EvaluationRequest(BaseModel):
    question: str
    student_answer: str
    context: str

@app.post("/api/upload")
async def upload_pdf(file: UploadFile = File(...)):
    if not file.filename.endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are supported.")
        
    file_path = os.path.join("data", file.filename)
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    try:
        engine.ingest_document(file.filename)
        return {"message": f"Successfully ingested {file.filename}!"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/generate_question")
def api_generate_question():
    if not engine.vector_store.chunks:
        raise HTTPException(status_code=400, detail="No documents indexed. Please upload a PDF first.")
        
    valid_chunks = [c for c in engine.vector_store.chunks if len(c) > 200]
    if not valid_chunks:
        valid_chunks = engine.vector_store.chunks
         
    context_chunk = random.choice(valid_chunks)
    question = generate_question(context_chunk)
    
    return {
        "question": question,
        "context": context_chunk
    }

@app.post("/api/evaluate_answer")
def api_evaluate_answer(req: EvaluationRequest):
    score = evaluate_answer(req.student_answer, req.context)
    feedback = generate_feedback(req.question, req.student_answer, req.context, score)
    return {
        "score": score,
        "feedback": feedback
    }

@app.get("/")
def read_root():
    return RedirectResponse(url="/static/index.html")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
