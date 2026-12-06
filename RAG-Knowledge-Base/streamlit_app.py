import os
import streamlit as st

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

from app import DB_PATH

load_dotenv()

st.set_page_config(
    page_title="RAG Knowledge Base",
    page_icon="📚"
)

st.title("📚 RAG Knowledge Base")
st.write("Ask questions about your documents and projects.")

@st.cache_resource
def load_database():
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    database = Chroma(
        persist_directory=str(DB_PATH),
        embedding_function=embeddings
    )

    return database


database = load_database()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    st.error("Groq API key is missing. Check your .env file.")
    st.stop()

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0,
    api_key=api_key
)

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

question = st.chat_input("Ask a question about your documents...")

if question:
    greetings = ["hi", "hello", "hey", "good morning", "good afternoon", "good evening"]

    if question.lower().strip() in greetings:
        answer = "Hello! 👋 Welcome to your RAG Knowledge Base. How can I help you with your documents and projects?"

        st.chat_message("user").write(question)
        st.chat_message("assistant").write(answer)

        st.stop()

if question:
    st.session_state.messages.append(
        {"role": "user", "content": question}
    )

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Searching your knowledge base..."):

            results = database.similarity_search_with_relevance_scores(
                question,
                k=6
            )

            context = "\n\n".join(
                document.page_content
                for document, score in results
            )

            prompt = f"""
Answer using only the information in the context below.

If the answer is not available, say:
"I could not find the answer in the available documents."

Context:
{context}

Question:
{question}
"""

            response = llm.invoke(prompt)
            answer = response.content

            st.markdown(answer)

            with st.expander("View sources and relevance scores"):
                for document, score in results:
                    st.write(
                        "Source:",
                        document.metadata.get("source", "Unknown source")
                    )
                    st.write(
                        "Page:",
                        document.metadata.get("page", "Not available")
                    )
                    st.write("Relevance score:", round(score, 3))
                    st.divider()

    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )