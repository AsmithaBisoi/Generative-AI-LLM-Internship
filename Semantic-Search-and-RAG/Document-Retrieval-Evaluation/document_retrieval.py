import csv
from pathlib import Path

import numpy as np
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer


# ---------------------------------------
# 1. File settings
# ---------------------------------------

BASE_DIR = Path(__file__).parent

PDF_PATH = BASE_DIR / "sample.pdf"
CSV_PATH = BASE_DIR / "retrieval_results.csv"
REPORT_PATH = BASE_DIR / "retrieval_results.txt"

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

CHUNK_SIZES = [500, 1000]
CHUNK_OVERLAP = 100
TOP_K = 3


# ---------------------------------------
# 2. Ten test questions
# ---------------------------------------

QUESTIONS = [
    "What is Retrieval-Augmented Generation (RAG)?",
    "What are the limitations of large language models?",
    "What is the main focus of this survey?",
    "What are the different types of information retrieval methods?",
    "How can retrieval improve language model responses?",
    "What are the applications of Retrieval-Augmented Generation?",
    "How can RAG systems be evaluated?",
    "What is the role of external knowledge in RAG?",
    "What challenges exist when deploying RAG systems?",
    "Why is domain-specific knowledge important for RAG?"
]


# ---------------------------------------
# 3. Extract text from PDF
# ---------------------------------------

def extract_pdf_pages():
    print("\nReading PDF...")

    if not PDF_PATH.exists():
        raise FileNotFoundError(
            f"PDF not found: {PDF_PATH}"
        )

    reader = PdfReader(str(PDF_PATH))
    pages = []

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""

        if text.strip():
            pages.append({
                "page": page_number,
                "text": text.strip()
            })

    print("Total PDF pages:", len(reader.pages))
    print("Pages containing text:", len(pages))

    if not pages:
        raise ValueError("No readable text found in the PDF.")

    return pages


# ---------------------------------------
# 4. Create text chunks
# ---------------------------------------

def create_chunks(pages, chunk_size):
    chunks = []

    for page in pages:
        text = page["text"]
        start = 0

        while start < len(text):
            end = start + chunk_size
            chunk_text = text[start:end].strip()

            if chunk_text:
                chunks.append({
                    "page": page["page"],
                    "text": chunk_text
                })

            if end >= len(text):
                break

            start = end - CHUNK_OVERLAP

    return chunks


# ---------------------------------------
# 5. Retrieve relevant passages
# ---------------------------------------

def retrieve_passages(model, chunks, question):
    chunk_texts = [chunk["text"] for chunk in chunks]

    chunk_embeddings = model.encode(
        chunk_texts,
        normalize_embeddings=True,
        show_progress_bar=False
    )

    question_embedding = model.encode(
        [question],
        normalize_embeddings=True
    )[0]

    similarities = np.dot(
        chunk_embeddings,
        question_embedding
    )

    top_indices = np.argsort(similarities)[::-1][:TOP_K]

    results = []

    for index in top_indices:
        results.append({
            "page": chunks[index]["page"],
            "text": chunks[index]["text"],
            "score": float(similarities[index])
        })

    return results


# ---------------------------------------
# 6. Evaluate both chunk sizes
# ---------------------------------------

def evaluate(model, pages):
    all_results = []

    for chunk_size in CHUNK_SIZES:
        print("\n" + "=" * 60)
        print("Testing chunk size:", chunk_size)
        print("=" * 60)

        chunks = create_chunks(pages, chunk_size)

        print("Number of chunks:", len(chunks))

        for number, question in enumerate(QUESTIONS, start=1):
            results = retrieve_passages(
                model,
                chunks,
                question
            )

            print(f"\nQuestion {number}: {question}")

            for rank, result in enumerate(results, start=1):
                print(
                    f"\nResult {rank} | "
                    f"Page {result['page']} | "
                    f"Similarity: {result['score']:.4f}"
                )

                print(result["text"][:500])

                all_results.append({
                    "chunk_size": chunk_size,
                    "question": question,
                    "rank": rank,
                    "page": result["page"],
                    "similarity_score": round(result["score"], 4),
                    "passage": result["text"]
                })

    return all_results


# ---------------------------------------
# 7. Save results to CSV and TXT
# ---------------------------------------

def save_results(results):
    print("\nSaving results...")

    with open(
        CSV_PATH,
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        fieldnames = [
            "chunk_size",
            "question",
            "rank",
            "page",
            "similarity_score",
            "passage"
        ]

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(results)

    with open(
        REPORT_PATH,
        "w",
        encoding="utf-8"
    ) as file:

        file.write("DOCUMENT RETRIEVAL EVALUATION\n")
        file.write("=" * 50 + "\n\n")

        for result in results:
            file.write(
                f"Chunk size: {result['chunk_size']}\n"
            )

            file.write(
                f"Question: {result['question']}\n"
            )

            file.write(
                f"Retrieved page: {result['page']}\n"
            )

            file.write(
                f"Similarity score: {result['similarity_score']}\n"
            )

            file.write(
                f"Passage: {result['passage']}\n"
            )

            file.write("-" * 50 + "\n\n")

    print("CSV saved:", CSV_PATH)
    print("Text report saved:", REPORT_PATH)


# ---------------------------------------
# 8. Main program
# ---------------------------------------

def main():
    print("DOCUMENT RETRIEVAL EVALUATION")
    print("=" * 50)

    pages = extract_pdf_pages()

    print("\nLoading embedding model...")
    model = SentenceTransformer(MODEL_NAME)

    print("Embedding model loaded successfully.")

    results = evaluate(model, pages)

    save_results(results)

    print("\nEvaluation completed!")
    print("Total retrieved passages:", len(results))


if __name__ == "__main__":
    main()