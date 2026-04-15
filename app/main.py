from fastapi import FastAPI, UploadFile, File
from typing import List
import os
from dotenv import load_dotenv
load_dotenv()
from app.rag import create_vector_store, generate_rag_answer

app = FastAPI()

UPLOAD_DIR = "data"
os.makedirs(UPLOAD_DIR, exist_ok=True)


# -------------------------------
# Health Check
# -------------------------------
@app.get("/")
def health_check():
    return {"status": "API running 🚀"}


# -------------------------------
# Upload Files
# -------------------------------
@app.post("/upload/")
async def upload_files(files: List[UploadFile] = File(...)):
    saved_files = []

    for file in files:
        file_path = os.path.join(UPLOAD_DIR, file.filename)

        with open(file_path, "wb") as f:
            content = await file.read()
            f.write(content)

        saved_files.append(file.filename)

    return {"message": "Files uploaded", "files": saved_files}


# -------------------------------
# Build Vector DB
# -------------------------------
@app.get("/embed/")
def embed_docs():
    create_vector_store()
    return {"message": "Vector DB ready"}


# -------------------------------
# Chat (MAIN FEATURE)
# -------------------------------
@app.get("/chat/")
def chat(query: str):
    answer = generate_rag_answer(query)

    return {
        "query": query,
        "answer": answer
    }

from app.agent import build_agent

agent = build_agent()

@app.get("/agent-chat/")
def agent_chat(query: str):
    result = agent.invoke({"query": query})

    return {
        "query": query,
        "analysis": result["analysis"],
        "answer": result["final_answer"]
    }
# -------------------------------
# Debug: Clear Data
# -------------------------------
@app.get("/clear/")
def clear_data():
    for file in os.listdir("data"):
        os.remove(os.path.join("data", file))

    return {"message": "Data cleared"}