# AssistantRAG

AssistantRAG is a local Retrieval-Augmented Generation (RAG) app that reads research papers and answers questions grounded in the document.

## Features
- Download research papers from URL
- Extract key sections (Abstract, Methods, Results, Discussion)
- Semantic search with FAISS + embeddings
- Local LLM via Ollama (Llama 3)
- Streamlit chatbot interface
- Runs fully offline (no API keys)

## Run the App
```bash
streamlit run app/streamlit_app.py 