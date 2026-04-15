import os
import fitz  # PyMuPDF
import docx
from langchain.text_splitter import RecursiveCharacterTextSplitter


# -------------------------------
# Load TXT File
# -------------------------------
def load_txt(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()


# -------------------------------
# Load PDF File
# -------------------------------
def load_pdf(file_path):
    text = ""
    pdf = fitz.open(file_path)

    for page in pdf:
        text += page.get_text()

    return text


# -------------------------------
# Load DOCX File
# -------------------------------
def load_docx(file_path):
    doc = docx.Document(file_path)
    text = ""

    for para in doc.paragraphs:
        text += para.text + "\n"

    return text


# -------------------------------
# Detect File Type + Extract Text
# -------------------------------
def extract_text(file_path):
    if file_path.endswith(".txt"):
        return load_txt(file_path)
    elif file_path.endswith(".pdf"):
        return load_pdf(file_path)
    elif file_path.endswith(".docx"):
        return load_docx(file_path)
    else:
        raise ValueError(f"Unsupported file format: {file_path}")


# -------------------------------
# Chunk Text for RAG
# -------------------------------
def chunk_text(text):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )

    chunks = splitter.split_text(text)
    return chunks


# -------------------------------
# Process All Files in Folder
# -------------------------------
def process_documents(data_dir="data"):
    all_chunks = []

    for file_name in os.listdir(data_dir):
        file_path = os.path.join(data_dir, file_name)

        try:
            text = extract_text(file_path)
            chunks = chunk_text(text)

            # Add metadata (important later)
            for chunk in chunks:
                all_chunks.append({
                    "content": chunk,
                    "source": file_name
                })

        except Exception as e:
            print(f"Error processing {file_name}: {e}")

    return all_chunks