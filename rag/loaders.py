from pathlib import Path
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from .config import CHUNK_SIZE, CHUNK_OVERLAP, EMBEDDING_MODEL


PARSED_DIR = Path("data/parsed_text")

def load_documents():
    docs = []
    for f in PARSED_DIR.glob("*.txt"):
        paper, section = f.stem.split("__", 1)
        docs.append(
            Document(
                page_content=f.read_text(),
                metadata={"paper": paper, "section": section}
            )
        )
    return docs

def chunk_docs(docs):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP
    )
    return splitter.split_documents(docs)

# def build_vectorstore(chunks):
#     embed = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)
#     return FAISS.from_documents(chunks, embed)

DB_DIR = Path("data/vectorstore")
DB_DIR.mkdir(parents=True, exist_ok=True)

def build_or_load_vectorstore(chunks):
    embed = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)

    if (DB_DIR / "index.faiss").exists():
        return FAISS.load_local(DB_DIR, embed, allow_dangerous_deserialization=True)

    vs = FAISS.from_documents(chunks, embed)
    vs.save_local(DB_DIR)
    return vs

