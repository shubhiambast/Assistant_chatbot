import sys
from pathlib import Path
import streamlit as st
from rag.rag_pipeline import run_rag

repo_root = Path(__file__).parent.parent.resolve()
sys.path.append(str(repo_root))

st.title("AssistantRAG: Your Personal Research Paper Chatbot")
st.markdown(
    "Link any research paper and ask questions and get context-grounded answers powered by a local LLM."
)

if "messages" not in st.session_state:
    st.session_state.messages = []
    
with st.sidebar:
    st.header("How to use")
    st.markdown("""
    1. Paste the URL of a research PDF.
    2. Ask any question about the paper.
    3. Get context-based answers from the document.
    
    Example questions:
    - What methods were used?
    - Summarize the results.
    - What experiments were performed?
    """) 

url = st.text_input("📄 Paste PDF URL here")
question = st.chat_input("💬 Ask any question about the paper") 

if question and url:
    st.session_state.messages.append(("user", question))

    with st.spinner("Reading paper!"):
        answer = run_rag(url, question)

    st.session_state.messages.append(("assistant", answer))

for role, msg in st.session_state.messages:
    with st.chat_message(role):
        if role == "assistant":
            st.markdown("---")  # horizontal line
            st.markdown("<h3 style='color:blue;'>Answer:</h3>", unsafe_allow_html=True)
        st.write(msg) 
