<div align="center">
  
# 🧠 AI PDF Tutor: Local RAG Pipeline

**An intelligent, fully-local Retrieval-Augmented Generation (RAG) system that reads your educational PDFs, generates conceptual questions, and semantically grades your answers.**

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.128.8-009688.svg?logo=fastapi)](https://fastapi.tiangolo.com)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.8.0-EE4C2C.svg?logo=pytorch)](https://pytorch.org/)
[![spaCy](https://img.shields.io/badge/spaCy-3.7.1-09A3D5.svg)](https://spacy.io/)

</div>

---

## 📖 Overview

The **AI PDF Tutor** transforms static PDF documents into an interactive learning experience. Upload a textbook or lecture notes, and the AI will systematically quiz you on the material. When you submit an answer, the system uses semantic similarity to evaluate your understanding and provides constructive, personalized feedback.

Designed with privacy and performance in mind, this project is built to run entirely locally, hooking into locally-hosted Large Language Models (LLMs) via LM Studio. No expensive cloud APIs required!

## ✨ Key Features

* **Advanced PDF Parsing:** High-speed text extraction using `PyMuPDF`.
* **Intelligent Sentence Chunking:** Semantic text splitting using `spaCy` to preserve contextual boundaries.
* **Local Vector Embeddings:** Zero-cost dense vector generation using HuggingFace's `all-MiniLM-L6-v2` (`Sentence-Transformers` & `PyTorch`).
* **Lightning-Fast Retrieval:** Highly optimized vector similarity search using Facebook's `FAISS` index.
* **Semantic Grading System:** Uses cosine similarity math to grade student answers based on conceptual meaning, rather than exact keyword matching.
* **Local LLM Integration:** Communicates with any local OpenAI-compatible endpoint (like LM Studio) via raw REST APIs for question generation and personalized tutoring feedback.
* **Modern SPA Interface:** A beautiful, responsive, glassmorphism-styled frontend strictly built with Vanilla HTML/CSS/JS that interacts seamlessly with the `FastAPI` backend.

---

## 🛠️ Architecture & Tech Stack

This project is a pristine implementation of a local AI pipeline from the ground up:

### Backend (Python)
* **Framework:** `FastAPI` + `Uvicorn`
* **NLP Processing:** `spaCy` (`en_core_web_sm`), `NLTK`
* **Embeddings:** `sentence-transformers`
* **Vector Database:** `FAISS` (Facebook AI Similarity Search)
* **API Comms:** `requests`, `python-dotenv`

### Frontend
* **UI Structure:** Vanilla `HTML5`
* **Styling:** Custom CSS3 with dynamic variables, keyframe animations, and Glassmorphism techniques.
* **Client Logic:** Vanilla `JavaScript` (Fetch API, DOM Manipulation)

---

## 🚀 Getting Started

### Prerequisites

1. Python 3.9+ installed on your machine.
2. [LM Studio](https://lmstudio.ai/) installed and running on your local network.

### Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/yourusername/ai-pdf-tutor.git
   cd ai-pdf-tutor
   ```

2. Set up the Python Virtual Environment:
   ```bash
   python -m venv venv
   
   # Windows:
   venv\Scripts\activate
   # Mac/Linux:
   source venv/bin/activate
   ```

3. Install requirements and the NLP model:
   ```bash
   pip install -r requirements.txt
   python -m spacy download en_core_web_sm
   ```

4. Configure your LLM Server:
   Open the `.env` file and set the IP address of your running LM Studio instance:
   ```env
   LM_STUDIO_API_BASE="http://127.0.0.1:1234/v1"
   ```

### Running the Application

Simply execute the included batch script (Windows) to boot the API and the UI simultaneously!

```bash
run.bat
```

*(Alternatively, you can manually run `uvicorn app:app --reload` and navigate to `http://localhost:8000`)*

---

## 💡 How the Machine Learning Pipeline Works

1. **Ingestion & Processing:** 
   When a PDF is uploaded, `PyMuPDF` extracts the raw text. The text is passed into `spaCy` which intelligently tokenizes it into sentences. Our custom chunking algorithm groups these sentences into 500-word blocks with a 50-word overlap.
2. **Embedding:** 
   The `Sentence-Transformers` neural network analyzes the chunks and converts the English text into 384-dimensional mathematical arrays (Vectors).
3. **Indexing:**
   These vectors are stored inside a flat `FAISS` index, mapping the contextual meaning of the document into a high-dimensional geometric space.
4. **Generation:**
   A random, dense chunk is pulled from the FAISS database and injected into a strict prompt template, which is sent over a local network REST call to the LLM (LM Studio). The LLM is instructed to act as a teacher and generate a conceptual question.
5. **Evaluation:**
   When the student answers, both the student's text and the original textbook chunk are passed back through the `Sentence-Transformer`. By calculating the **Cosine Similarity** between the two vectors, the system can mathematically determine if the student conceptually understood the material, entirely avoiding brittle string-matching algorithms.

---

## 🙏 Credits & Acknowledgements 

This project was built standing on the shoulders of incredible open-source communities:

* [Meta AI](https://ai.meta.com/) - For open-sourcing the amazing **FAISS** similarity search library.
* [HuggingFace](https://huggingface.co/) & [UKPLab](https://github.com/UKPLab/sentence-transformers) - For the accessible **Sentence-Transformer** deep learning architecture and `all-MiniLM` models.
* [Explosion AI](https://explosion.ai/) - For creating **spaCy**, the robust industrial-strength NLP library in Python.
* [LM Studio](https://lmstudio.ai/) - For making local LLM hosting trivial with OpenAI-compatible server wrappers.
* [Artifex Software](https://artifex.com/) - Creators of the lightning-fast **PyMuPDF**.
* [Tiangolo](https://github.com/tiangolo) - Creator of **FastAPI**.

---
*Created as a demonstration of modern, localized AI workflows & RAG pipelines.*
