import os
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

load_dotenv()

# Project configuration
DOCUMENTS_PATH = "documents"
DB_PATH = "chroma_db"

# Load PDF documents
def load_documents():
    loader = PyPDFDirectoryLoader(DOCUMENTS_PATH)
    documents = loader.load()
    return documents

# Split documents into smaller chunks
def split_documents(documents):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )
    return splitter.split_documents(documents)

# Create vector database
def create_vector_database(chunks):
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    database = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=DB_PATH
    )
    return database

# Answer questions using retrieved documents
def answer_question(database, question):
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("Groq API key is missing.")

    llm = ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0
    )

    results = database.similarity_search(question, k=3)

    context = "\n\n".join(
        document.page_content for document in results
    )

    prompt = f"""
    Answer the question using only the following context.

    Context:
    {context}

    Question:
    {question}

    If the answer is not available in the context,
    say that you cannot find the answer in the documents.
    """

    response = llm.invoke(prompt)

    print("\nAnswer:")
    print(response.content)

    print("\nSources:")
    for document in results:
        print(
            document.metadata.get("source"),
            "Page:",
            document.metadata.get("page")
        )

def main():
    print("RAG Knowledge Base")

    documents = load_documents()

    if not documents:
        print("No PDF documents found.")
        return

    chunks = split_documents(documents)
    database = create_vector_database(chunks)

    print(f"\nIndexed {len(documents)} document pages.")

    while True:
        question = input("\nAsk a question (or type exit): ")

        if question.lower() == "exit":
            break

        answer_question(database, question)

if __name__ == "__main__":
    main()
