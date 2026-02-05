from .download import download_pdf, fetch_pdf_from_url 
from .parser import parse_pdf
from .loaders import load_documents, chunk_docs, build_or_load_vectorstore
from .llm import build_chain
from .utils import reset_workspace, is_new_paper

_cached_vs = None

def run_rag(url, question):

    global _cached_vs

    # Check if this is a new paper
    if is_new_paper(url):
        reset_workspace()  # clear old data
        try:
            pdf_path = fetch_pdf_from_url(url)
        except Exception as e:
            return f"Could not fetch PDF: {e}"

        # parse and chunk
        parse_pdf(pdf_path)
        docs = load_documents()
        chunks = chunk_docs(docs)
        # build vectorstore
        _cached_vs = build_or_load_vectorstore(chunks)

    # If paper is the same, reuse vectorstore
    vs = _cached_vs
    if vs is None:
        return "No paper loaded. Please provide a valid PDF or URL."

    # Build RAG chain and answer
    rag = build_chain(vs)
    result = rag.invoke(question)

    return result["result"] 