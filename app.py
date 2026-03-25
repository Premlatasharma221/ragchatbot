from rag_pipeline import ask_question
import streamlit as st
from rag_pipeline import ask_question

# Page title
st.set_page_config(page_title="RAG Chatbot")

st.title(" RAG Chatbot")
st.write("Ask questions from your document")

# Input box
query = st.text_input("Enter your question:")

# Button
if st.button("Ask"):
    if query:
        answer, sources = ask_question(query)

        st.subheader("Answer:")
        st.write(answer)

        st.subheader("Sources:")
        for src in sources:
            st.write(src)
    else:
        st.warning("Please enter a question")