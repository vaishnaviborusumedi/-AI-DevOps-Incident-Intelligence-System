# 🚀 Agentic DevOps Incident Intelligence System

An AI-powered system that performs **root cause analysis (RCA)** on DevOps incidents using **RAG (Retrieval-Augmented Generation)** and **LangGraph agents**.

---

## 📌 Problem Statement

DevOps teams often struggle to quickly analyze incidents due to:

* Scattered documentation (runbooks, postmortems)
* Manual RCA processes
* Lack of pattern detection across incidents

---

## 💡 Solution

This project builds an **AI-driven incident intelligence system** that:

* Understands historical incident data
* Detects patterns across incidents
* Generates structured root cause analysis
* Suggests actionable remediation steps

---

## 🧠 System Architecture

```
Streamlit UI
   ↓
FastAPI Backend
   ↓
LangGraph Agent (Multi-step reasoning)
   ↓
RAG Pipeline (ChromaDB)
   ↓
Groq LLM (LLaMA 3.1)
```

---

## ⚙️ Key Features

* 📂 Multi-file upload (TXT, PDF, DOCX)
* 🔍 Semantic search using vector embeddings
* 🧠 Agent-based RCA reasoning (LangGraph)
* 📊 Pattern detection across incidents
* 🤖 Context-aware responses using RAG
* 💬 Interactive UI using Streamlit
* 📦 Structured RCA output (Root Cause, Reason, Fix)

---

## 🛠️ Tech Stack

* **Backend:** FastAPI
* **Frontend:** Streamlit
* **LLM:** Groq (LLaMA 3.1)
* **Frameworks:** LangChain, LangGraph
* **Vector DB:** ChromaDB
* **Embeddings:** HuggingFace
* **Document Parsing:** PyMuPDF, python-docx

---

## 🚀 How It Works

1. Upload incident documents (runbooks, reports, postmortems)
2. System processes and chunks documents
3. Embeddings are stored in a vector database
4. User asks a question
5. LangGraph agent:

   * Retrieves relevant incidents
   * Analyzes patterns
   * Generates RCA
6. Final structured response is returned

---

## ▶️ How to Run Locally

### 1. Clone Repository

```
git clone https://github.com/your-username/ai-devops-intelligence.git
cd ai-devops-intelligence
```

### 2. Install Dependencies

```
pip install -r requirements.txt
```

### 3. Add API Key

Create a `.env` file:

```
GROQ_API_KEY=your_api_key_here
```

### 4. Run Backend

```
uvicorn app.main:app --reload
```

### 5. Run Frontend

```
streamlit run streamlit_app.py
```

---

## 📊 Example Output

### 🔹 Analysis

* Identifies recurring failure patterns
* Detects root cause indicators
* Highlights repeated issues

### 🔹 RCA Output

* **Root Cause:** Unoptimized database queries
* **Reason:** Resource exhaustion due to inefficient queries
* **Fix:** Query optimization + load testing

---

## 🎯 Future Improvements

* 🔸 Incident similarity scoring
* 🔸 Confidence scoring
* 🔸 Timeline extraction
* 🔸 Slack alert integration

---

## 💼 Resume Highlights

* Built an **agentic AI system** using LangGraph for multi-step reasoning
* Implemented **RAG pipeline** for context-aware incident analysis
* Designed a **full-stack GenAI application** (FastAPI + Streamlit)
* Integrated **Groq LLM for fast and accurate inference**

---

## 🤝 Contributing

Feel free to fork, improve, and contribute to this project!

---

## ⭐ Acknowledgements

* LangChain & LangGraph
* Groq API
* HuggingFace
* Streamlit

---
