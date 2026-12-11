import os
from pathlib import Path

import numpy as np
from dotenv import load_dotenv
from groq import Groq
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer


# Project paths
BASE_DIR = Path(__file__).resolve().parent
PDF_PATH = (
    BASE_DIR.parent
    / "Document-Retrieval-Evaluation"
    / "sample.pdf"
)

# Settings
CHUNK_SIZE = 700
CHUNK_OVERLAP = 100
TOP_K = 4
MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"
FALLBACK = "I could not find this in the document"


def load_pdf(pdf_path):
    reader = PdfReader(str(pdf_path))
    pages = []

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""

        if text.strip():
            pages.append({
                "page": page_number,
                "text": text
            })

    return pages


def create_chunks(pages):
    chunks = []

    for page in pages:
        text = page["text"]
        start = 0

        while start < len(text):
            end = start + CHUNK_SIZE
            chunk_text = text[start:end].strip()

            if chunk_text:
                chunks.append({
                    "page": page["page"],
                    "text": chunk_text
                })

            start += CHUNK_SIZE - CHUNK_OVERLAP

    return chunks


def retrieve_passages(question, chunks, model):
    chunk_texts = [chunk["text"] for chunk in chunks]

    chunk_embeddings = model.encode(
        chunk_texts,
        normalize_embeddings=True
    )

    question_embedding = model.encode(
        [question],
        normalize_embeddings=True
    )[0]

    scores = np.dot(chunk_embeddings, question_embedding)

    best_indices = np.argsort(scores)[::-1][:TOP_K]

    results = []

    for index in best_indices:
        results.append({
            "page": chunks[index]["page"],
            "text": chunks[index]["text"],
            "score": float(scores[index])
        })

    return results


def generate_answer(question, passages, client):
    context = "\n\n".join(
        f"Page {item['page']}: {item['text']}"
        for item in passages
    )

    prompt = f"""
You are a document question-answering assistant.

Answer the user's question using ONLY the document passages below.

Rules:
1. Do not use outside knowledge.
2. Do not invent facts.
3. If the passages do not contain enough evidence,
   respond with exactly:
   {FALLBACK}
4. Give a clear and simple answer.
5. Mention the source page numbers used.

DOCUMENT PASSAGES:
{context}

USER QUESTION:
{question}
"""

    response = client.chat.completions.create(
        model=os.getenv("GROQ_MODEL", "openai/gpt-oss-20b"),
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0
    )

    return response.choices[0].message.content.strip()


def main():
    load_dotenv()

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        print("GROQ_API_KEY is missing.")
        print("We will configure your API key before running the project.")
        return

    if not PDF_PATH.exists():
        print(f"PDF not found: {PDF_PATH}")
        return

    print("Loading PDF...")
    pages = load_pdf(PDF_PATH)

    print("Creating text chunks...")
    chunks = create_chunks(pages)

    print(f"PDF pages loaded: {len(pages)}")
    print(f"Text chunks created: {len(chunks)}")

    print("Loading embedding model...")
    embedding_model = SentenceTransformer(MODEL_NAME)

    client = Groq(api_key=api_key)

    print("\nChat with Your Notes is ready!")
    print("Type 'exit' to stop.\n")

    while True:
        question = input("Ask a question: ").strip()

        if question.lower() == "exit":
            print("Thank you!")
            break

        if not question:
            continue

        print("\nSearching your document...")

        passages = retrieve_passages(
            question,
            chunks,
            embedding_model
        )

        answer = generate_answer(
            question,
            passages,
            client
        )

        print("\nAnswer:")
        print(answer)

        print("\nRetrieved source pages:")
        for item in passages:
            print(
                f"Page {item['page']} "
                f"(similarity: {item['score']:.4f})"
            )

        print("\n" + "-" * 60 + "\n")


if __name__ == "__main__":
    main()