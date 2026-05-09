import tempfile
import os
import streamlit as st
from ingest import ingest
from query import answer_question

st.set_page_config(page_title="Chat with PDF", layout="centered")
st.title("Chat with your PDF")

if "messages" not in st.session_state:
    st.session_state.messages = []

if "ingested" not in st.session_state:
    st.session_state.ingested = False

with st.sidebar:
    st.header("Upload Document")
    uploaded_file = st.file_uploader("Choose a PDF", type="pdf")

    if uploaded_file and not st.session_state.ingested:
        file_bytes = uploaded_file.read()
        if not file_bytes.startswith(b"%PDF"):
            st.error("Uploaded file does not appear to be a valid PDF.")
        else:
            with st.spinner("Ingesting document..."):
                with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
                    tmp.write(file_bytes)
                    tmp_path = tmp.name
                try:
                    ingest(tmp_path)
                finally:
                    os.unlink(tmp_path)
            st.session_state.ingested = True
            st.success("Ready! Ask your questions.")

    if st.session_state.ingested:
        if st.button("Upload a new document"):
            st.session_state.ingested = False
            st.session_state.messages = []
            st.rerun()

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

if not st.session_state.ingested:
    st.info("Upload a PDF in the sidebar to get started.")
else:
    if prompt := st.chat_input("Ask a question about your document..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.write(prompt)

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                answer = answer_question(prompt)
            st.write(answer)

        st.session_state.messages.append({"role": "assistant", "content": answer})
