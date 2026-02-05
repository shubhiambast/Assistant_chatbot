from .download import download_pdf, fetch_pdf_from_url 
from .parser import parse_pdf
from .loaders import load_documents, chunk_docs, build_or_load_vectorstore
from .llm import build_chain

def run_rag(url, question):
    # pdf = download_pdf(url)
    try:
        pdf_path = fetch_pdf_from_url(url)
    except Exception as e:
        return f"⚠️ Could not fetch PDF: {e}"
    parse_pdf(pdf_path)

    docs = load_documents()
    chunks = chunk_docs(docs)
    # vs = build_vectorstore(chunks)
    vs = build_or_load_vectorstore(chunks)

    rag = build_chain(vs)
    result = rag.invoke(question)

    return result["result"]
