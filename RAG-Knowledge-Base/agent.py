import os
from pathlib import Path

from dotenv import load_dotenv
from ddgs import DDGS

from langchain_groq import ChatGroq
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_core.tools import tool

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

DB_PATH = BASE_DIR / "chroma_db"


# Tool 1: Calculator
@tool
def calculator(expression: str) -> str:
    """Calculate basic mathematical expressions."""
    allowed = "0123456789+-*/(). "
    if not expression or any(c not in allowed for c in expression):
        return "Invalid mathematical expression."

    try:
        return str(eval(expression, {"__builtins__": {}}, {}))
    except Exception:
        return "Could not calculate this expression."


# Tool 2: Web Search
@tool
def web_search(query: str) -> str:
    """Search the web for information."""
    try:
        results = DDGS().text(query, max_results=3)

        if not results:
            return "No web results found."

        return "\n".join(
            f"Title: {r.get('title')}\n"
            f"Information: {r.get('body')}\n"
            f"Source: {r.get('href')}"
            for r in results
        )
    except Exception as error:
        return f"Web search failed: {error}"


# Tool 3: Document Retrieval
@tool
def document_retrieval(question: str) -> str:
    """Find relevant information in the local ChromaDB knowledge base."""
    try:
        embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )

        database = Chroma(
            persist_directory=str(DB_PATH),
            embedding_function=embeddings
        )

        results = database.similarity_search(question, k=3)

        if not results:
            return "No relevant information found in the documents."

        return "\n\n".join(
            f"Content: {doc.page_content}\n"
            f"Source: {doc.metadata.get('source', 'Unknown')}"
            for doc in results
        )
    except Exception as error:
        return f"Document retrieval failed: {error}"


# Initialize Groq
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("Groq API key not found. Check your .env file.")

llm = ChatGroq(
    model="qwen/qwen3.8-27b",
    temperature=0,
    api_key=api_key
)

tools = [calculator, web_search, document_retrieval]

llm_with_tools = llm.bind_tools(tools,tool_choice="auto")


# Run the AI agent
def run_agent(question):
    messages = [
        {
            "role": "system",
            "content": (
                "You are a helpful AI assistant. "
                "Use the available tools when needed. "
                "Use document retrieval for questions about local documents."
            )
        },
        {"role": "user", "content": question}
    ]

    response = llm_with_tools.invoke(messages)

    if response.tool_calls:
        messages.append(response)

        for tool_call in response.tool_calls:
            selected_tool = next(
                t for t in tools if t.name == tool_call["name"]
            )

            result = selected_tool.invoke(tool_call["args"])

            messages.append({
                "role": "tool",
                "tool_call_id": tool_call["id"],
                "content": str(result)
            })

        response = llm.invoke(messages)

    return response.content


if __name__ == "__main__":
    print("\nThree-Tool AI Agent")
    print("-------------------")
    print("Tools: Calculator, Web Search, Document Retrieval")
    print("Type exit to stop.")

    while True:
        question = input("\nAsk a question: ").strip()

        if question.lower() == "exit":
            print("Goodbye!")
            break

        try:
            print("\nAnswer:")
            print(run_agent(question))
        except Exception as error:
            print(f"Error: {error}")