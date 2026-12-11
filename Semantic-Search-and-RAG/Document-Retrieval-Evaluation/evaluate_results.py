import csv
from pathlib import Path

BASE_DIR = Path(__file__).parent

INPUT_FILE = BASE_DIR / "retrieval_results.csv"
OUTPUT_FILE = BASE_DIR / "evaluated_results.csv"

# Manual evaluation of retrieved passages.
# Yes = directly contains useful answer information
# Partial = related, but does not fully answer
# No = does not answer

evaluations = {
    (500, 1, 1): ("Partial", "Discusses iterative retrieval, not the full RAG definition."),
    (500, 1, 2): ("Partial", "Discusses retrieval quality and efficiency."),
    (500, 1, 3): ("Partial", "Discusses RAG architecture, but not a complete definition."),

    (500, 2, 1): ("No", "Bibliography and references."),
    (500, 2, 2): ("No", "Bibliography and references."),
    (500, 2, 3): ("No", "Bibliography and references."),

    (500, 3, 1): ("Yes", "Relevant survey contribution information."),
    (500, 3, 2): ("Partial", "Discusses answer evaluation, not the survey's overall focus."),
    (500, 3, 3): ("Partial", "Discusses question answering and related challenges."),

    (500, 4, 1): ("Yes", "Explains four retrieval-fusion types."),
    (500, 4, 2): ("Yes", "Explains retrieval-fusion methods."),
    (500, 4, 3): ("No", "Mostly references."),

    (500, 5, 1): ("No", "Bibliography and references."),
    (500, 5, 2): ("No", "Bibliography and references."),
    (500, 5, 3): ("No", "Bibliography and references."),

    (500, 6, 1): ("No", "Bibliography and references."),
    (500, 6, 2): ("No", "Bibliography and references."),
    (500, 6, 3): ("Partial", "Contains the survey abstract, but not a direct applications list."),

    (500, 7, 1): ("Yes", "Discusses future evaluation requirements."),
    (500, 7, 2): ("Yes", "Describes RAG evaluation metrics and challenges."),
    (500, 7, 3): ("Yes", "Explains human evaluation methods."),

    (500, 8, 1): ("Yes", "Explains how external memory supports agents."),
    (500, 8, 2): ("Partial", "Discusses security risks of external knowledge sources."),
    (500, 8, 3): ("Partial", "Compares RAG with long-context models."),

    (500, 9, 1): ("Yes", "Lists production deployment constraints."),
    (500, 9, 2): ("Yes", "Discusses system-level efficiency."),
    (500, 9, 3): ("Yes", "Explains latency, cost, throughput and memory constraints."),

    (500, 10, 1): ("Partial", "Discusses RAG and long-context models."),
    (500, 10, 2): ("Yes", "Explains how specialized knowledge bases provide domain expertise."),
    (500, 10, 3): ("Yes", "Discusses domain-specific knowledge bases and benchmarks."),

    (1000, 1, 1): ("Yes", "Clearly explains the three-step RAG workflow."),
    (1000, 1, 2): ("Partial", "Discusses generator architecture and input-length requirements."),
    (1000, 1, 3): ("Partial", "Describes the survey structure, not a direct RAG definition."),
    (1000, 2, 1): ("No", "Bibliography and references.")
}

# Read original retrieval results
with INPUT_FILE.open("r", encoding="utf-8-sig", newline="") as source:
    reader = csv.DictReader(source)
    rows = list(reader)

# Add question numbers based on question order within each chunk size
question_numbers = {}
question_counts = {}

for row in rows:
    chunk_size = int(row["chunk_size"])
    question = row["question"]

    if chunk_size not in question_numbers:
        question_numbers[chunk_size] = {}

    if question not in question_numbers[chunk_size]:
        question_counts[chunk_size] = question_counts.get(chunk_size, 0) + 1
        question_numbers[chunk_size][question] = question_counts[chunk_size]

# Add serial numbers and evaluation columns
for serial_number, row in enumerate(rows, start=1):

    chunk_size = int(row["chunk_size"])
    question = row["question"]
    rank = int(row["rank"])

    question_number = question_numbers[chunk_size][question]

    key = (chunk_size, question_number, rank)

    answer, notes = evaluations.get(
        key,
        ("Not evaluated", "Review this passage manually.")
    )

    row["S.No."] = serial_number
    row["answer_found"] = answer
    row["evaluation_notes"] = notes

# Put S.No. as the first column
fieldnames = [
    "S.No.",
    "chunk_size",
    "question",
    "rank",
    "page",
    "similarity_score",
    "passage",
    "answer_found",
    "evaluation_notes"
]

# Save evaluated results
with OUTPUT_FILE.open("w", encoding="utf-8-sig", newline="") as output:
    writer = csv.DictWriter(output, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)

print("Evaluation file created successfully!")
print(f"Total retrieved passages: {len(rows)}")
print("Serial numbers added successfully!")
print(f"Saved to: {OUTPUT_FILE}")