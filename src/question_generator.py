import os
from dotenv import load_dotenv
from llama_index.llms.openai import OpenAI
from llama_index.core.llms import ChatMessage

load_dotenv()

# Default connection settings for LM Studio's Local Server
LM_STUDIO_API_BASE = os.getenv("LM_STUDIO_API_BASE", "http://localhost:1234/v1")
LM_STUDIO_API_KEY = "lm-studio" # API key is usually ignored by LM Studio

def get_llm(temperature: float = 0.7) -> OpenAI:
    """
    Initialize an LLM client configured to speak to the local LM Studio instance.
    We use the OpenAI class from LlamaIndex because LM Studio provides an OpenAI-compatible API.
    """
    return OpenAI(
        api_base=LM_STUDIO_API_BASE,
        api_key=LM_STUDIO_API_KEY,
        temperature=temperature,
        model="local-model" # LM Studio uses whatever model is currently loaded
    )

def generate_question(context_text: str) -> str:
    """
    Generate a conceptual question based on retrieved context.
    """
    llm = get_llm(temperature=0.7)
    
    prompt = f"""
    You are a helpful teacher.
    Based on the following document context, generate ONE clear, conceptual question for a student.
    Ensure the question tests understanding of the core concept.
    
    Context:
    {context_text}
    
    Output ONLY the question text without any extra conversational filler.
    """
    
    messages = [
        ChatMessage(role="system", content="You are an AI tutor generating conceptual questions."),
        ChatMessage(role="user", content=prompt)
    ]
    
    try:
        response = llm.chat(messages)
        return response.message.content.strip()
    except Exception as e:
        print(f"Error communicating with LLM (Is LM Studio running?): {e}")
        return "Could not generate question due to LLM connection error."

def generate_feedback(question: str, student_answer: str, context: str, eval_score: float) -> str:
    """
    Generate feedback based on the student's answer and evaluation score.
    """
    llm = get_llm(temperature=0.3) # Lower temp for more factual feedback
    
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
        ChatMessage(role="system", content="You are a helpful and encouraging AI tutor giving feedback."),
        ChatMessage(role="user", content=prompt)
    ]
    
    try:
        response = llm.chat(messages)
        return response.message.content.strip()
    except Exception as e:
        print(f"Error communicating with LLM: {e}")
        return "Feedback unavailable due to LLM connection error."
