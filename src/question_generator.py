import os
import requests
from dotenv import load_dotenv

load_dotenv()

# Default connection settings for LM Studio's Local Server
LM_STUDIO_API_BASE = os.getenv("LM_STUDIO_API_BASE", "http://localhost:1234/v1")

def chat_complete(messages: list, temperature: float = 0.7) -> str:
    """
    Helper function to send a chat completion request directly to LM Studio 
    using the standard OpenAI REST API format via requests.
    """
    url = f"{LM_STUDIO_API_BASE}/chat/completions"
    
    payload = {
        "messages": messages,
        "temperature": temperature,
        "model": "local-model" # LM Studio ignores this and uses the loaded model
    }
    
    try:
        response = requests.post(url, json=payload, timeout=60)
        response.raise_for_status()
        data = response.json()
        
        return data["choices"][0]["message"]["content"].strip()
    except Exception as e:
        print(f"Error communicating with LM Studio at {LM_STUDIO_API_BASE}:\n{e}")
        raise

def generate_question(context_text: str) -> str:
    """
    Generate a conceptual question based on retrieved context.
    """
    prompt = f"""
    You are a helpful teacher.
    Based on the following document context, generate ONE clear, conceptual question for a student.
    Ensure the question tests understanding of the core concept.
    
    Context:
    {context_text}
    
    Output ONLY the question text without any extra conversational filler.
    """
    
    messages = [
        {"role": "system", "content": "You are an AI tutor generating conceptual questions."},
        {"role": "user", "content": prompt}
    ]
    
    try:
        return chat_complete(messages, temperature=0.7)
    except Exception:
        return "Could not generate question due to LLM connection error."

def generate_feedback(question: str, student_answer: str, context: str, eval_score: float) -> str:
    """
    Generate feedback based on the student's answer and evaluation score.
    """
    grade = "Correct" if eval_score >= 0.8 else "Partial" if eval_score >= 0.5 else "Incorrect"
    
    prompt = f"""
    The student answered a question based on the reference context.
    
    Question: {question}
    Student Answer: {student_answer}
    
    Reference Context: 
    {context}
    
    Semantic Accuracy Score: {eval_score:.2f} (Grade: {grade})
    
    Please provide constructive feedback to the student.
    1. Acknowledge what parts (if any) of their answer were correct or on the right track.
    2. Explain what they missed or got wrong according to the reference context.
    3. State clearly what the ideal response would incorporate.
    
    Be encouraging and concise (3-4 sentences maximum).
    """
    
    messages = [
        {"role": "system", "content": "You are a helpful and encouraging AI tutor giving feedback."},
        {"role": "user", "content": prompt}
    ]
    
    try:
        # Lower temp for more factual feedback
        return chat_complete(messages, temperature=0.3)
    except Exception:
        return "Feedback unavailable due to LLM connection error."
