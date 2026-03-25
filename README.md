# RAG Chatbot (Free & Local)

A simple Retrieval-Augmented Generation (RAG) chatbot built using **LangChain, HuggingFace, and Streamlit** — completely free and runs locally (no API required).

---

## Features

- Load and process text documents
- Chunking using RecursiveCharacterTextSplitter
- Semantic search using FAISS
- Local LLM (GPT-2 / HuggingFace models)
- Interactive chatbot UI using Streamlit
- No API key required (100% free)

---

## 🏗️ Tech Stack

- Python
- LangChain
- HuggingFace Transformers
- FAISS (Vector Database)
- Streamlit

---

## 📁 Project Structure
│
├── app.py # Streamlit frontend
├── rag_pipeline.py # Backend logic (RAG pipeline)
├── requirements.txt # Dependencies
└── data/
└── sample.txt # Input document

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/rag-chatbot.git
cd rag-chatbot

2. Create virtual environment
python -m venv venv
venv\Scripts\activate   # Windows

3. Install dependencies
pip install -r requirements.txt

Run the App
streamlit run app.py