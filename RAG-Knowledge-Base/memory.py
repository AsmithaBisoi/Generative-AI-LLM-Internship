from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import StateGraph, START, END, MessagesState
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage
from dotenv import load_dotenv
from pathlib import Path
import os

# Load API key
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

# Initialize Groq model
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY was not found in the .env file.")

llm = ChatGroq(
    model="qwen/qwen3.8-27b",
    temperature=0,
    api_key=api_key
)

# Memory settings
selected_mode = "buffer"
conversation_summary = ""

# Generate a conversation summary
def generate_summary(messages, previous_summary=""):
    conversation = "\n".join(
        f"{message.type}: {message.content}"
        for message in messages
    )

    prompt = (
        "Update the following conversation summary. "
        "Keep important facts, preferences, and context. "
        "Do not invent information.\n\n"
        f"Previous summary:\n{previous_summary}\n\n"
        f"New conversation:\n{conversation}"
    )

    return llm.invoke(prompt).content


# Chatbot response function
def chatbot(state: MessagesState):
    messages = state["messages"]

    if selected_mode == "buffer":
        # Buffer memory: use the complete conversation
        prompt_messages = messages

    elif selected_mode == "window":
        # Window memory: use only the latest 6 messages
        prompt_messages = messages[-6:]

    else:
        # Summary memory: use summary plus recent messages
        summary_message = SystemMessage(
            content=(
                "Conversation summary so far:\n"
                + (conversation_summary or "No summary available yet.")
            )
        )
        prompt_messages = [summary_message] + messages[-4:]

    response = llm.invoke(prompt_messages)

    return {"messages": [response]}


# Build LangGraph
builder = StateGraph(MessagesState)
builder.add_node("chatbot", chatbot)
builder.add_edge(START, "chatbot")
builder.add_edge("chatbot", END)

# Enable persistent memory during this running session
memory = InMemorySaver()
app = builder.compile(checkpointer=memory)

# Conversation ID
config = {"configurable": {"thread_id": "user-1"}}

print("\nAI Chatbot - Conversational Memory")
print("----------------------------------")
print("Available memory types:")
print("1. buffer  - Remembers the full conversation")
print("2. summary - Uses a running conversation summary")
print("3. window  - Remembers the latest 6 messages")
print("\nCommands: buffer, summary, window, show summary, exit")

while True:
    question = input("\nYou: ").strip()

    if not question:
        continue

    if question.lower() == "exit":
        print("Goodbye!")
        break

    if question.lower() in ["buffer", "summary", "window"]:
        selected_mode = question.lower()
        print(f"Memory mode changed to: {selected_mode}")
        continue

    if question.lower() == "show summary":
        if conversation_summary:
            print("\nConversation Summary:")
            print(conversation_summary)
        else:
            print("No summary available yet.")
        continue

    result = app.invoke(
        {"messages": [{"role": "user", "content": question}]},
        config
    )

    print("\nAI:", result["messages"][-1].content)

    # Update summary when summary memory is selected
    if selected_mode == "summary":
        conversation_summary = generate_summary(
            result["messages"],
            conversation_summary
        )
        print("\n[Conversation summary updated]")