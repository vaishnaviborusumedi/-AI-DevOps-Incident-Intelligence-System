from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from groq import Groq as GroqClient
from app.utils import process_documents


# -------------------------------
# Initialize Embedding Model
# -------------------------------
def get_embedding_model():
    return HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )



# -------------------------------
# Create Vector Store
# -------------------------------
def create_vector_store():
    chunks = process_documents()

    texts = [chunk["content"] for chunk in chunks]
    metadatas = [{"source": chunk["source"]} for chunk in chunks]

    embedding_model = get_embedding_model()

    vectorstore = Chroma.from_texts(
        texts=texts,
        embedding=embedding_model,
        metadatas=metadatas,
        persist_directory="vectorstore"
    )

    return vectorstore


# -------------------------------
# Load Existing Vector Store
# -------------------------------
def load_vector_store():
    embedding_model = get_embedding_model()

    vectorstore = Chroma(
        persist_directory="vectorstore",
        embedding_function=embedding_model
    )

    return vectorstore


# -------------------------------
# Semantic Search
# -------------------------------
def retrieve_docs(query, k=3):
    vectorstore = load_vector_store()

    results = vectorstore.similarity_search(query, k=k)

    return results

import os


# -------------------------------
# Initialize Groq LLM
# -------------------------------
def get_llm():
    return GroqClient(api_key=os.getenv("GROQ_API_KEY"))
print("API KEY:", os.getenv("GROQ_API_KEY"))


# -------------------------------
# RAG Answer Generation
# -------------------------------
def generate_rag_answer(query):
    docs = retrieve_docs(query)

    context = "\n\n".join([doc.page_content for doc in docs])

    prompt = f"""
You are a DevOps SRE expert.

Based ONLY on the provided context, answer the question.
Return in this format:
- Root Cause:
- Reason:
- Fix:

Context:
{context}

Question:
{query}

Instructions:
- Identify root cause clearly
- Provide reasoning
- Suggest actionable fix
- Do not hallucinate

Answer:
"""

    client = get_llm()

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content