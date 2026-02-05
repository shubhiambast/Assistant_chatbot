from langchain_ollama import OllamaLLM
from langchain_classic.chains import RetrievalQA
from langchain_core.prompts import PromptTemplate
from .config import LLM_MODEL, TOP_K

RAG_PROMPT = PromptTemplate(
    input_variables=["context", "question"],
    template="""
You are an AI research assistant.

Use ONLY the context below.
Provide:
1. A clear, step-by-step explanation.
2. Any formulas or mathematical reasoning.
3. Limitations, assumptions, and failure modes.
4. Cite the paper and section.

If information is missing in the context, say so clearly.

Context:
{context}

Question:
{question}

Answer:
"""
)


def load_llm():
    return OllamaLLM(model=LLM_MODEL, temperature=0.2)

def build_chain(vs):
    llm = load_llm()
    retriever = vs.as_retriever(search_kwargs={"k": TOP_K})

    return RetrievalQA.from_chain_type(
        llm=llm,
        retriever=retriever,
        chain_type="stuff",
        chain_type_kwargs={"prompt": RAG_PROMPT},
        return_source_documents=True
    )
    

