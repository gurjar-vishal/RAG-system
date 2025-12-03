import sys
import os

project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(project_root)

from backend.app import process_file, ask
import streamlit as st

st.title("Enterprise RAG Assistant")

uploaded = st.file_uploader("Upload PDF", type=["pdf"])

if uploaded:
    with open("temp.pdf", "wb") as f:
        f.write(uploaded.read())
    process_file("temp.pdf")
    st.success("Document processed!")

query = st.text_input("Ask a question:")

if st.button("Submit"):
    reply = ask(query)
    st.write(reply)
