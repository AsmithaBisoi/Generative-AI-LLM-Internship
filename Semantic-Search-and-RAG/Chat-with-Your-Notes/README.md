Chat with Your Notes

Project Overview

Chat with Your Notes is a Python-based PDF question-answering application that uses Retrieval-Augmented Generation (RAG).

Users can ask questions about a PDF document and receive answers based on its content, along with relevant source page references.

Features

- Extracts text from PDF documents.
- Splits extracted text into smaller chunks.
- Generates text embeddings using Sentence Transformers.
- Retrieves relevant passages using semantic similarity.
- Generates answers using the Groq API.
- Displays source page references.
- Returns a fallback response when the document does not contain sufficient information.

Technologies Used

- Python
- PyPDF
- Sentence Transformers
- NumPy
- Groq API
- python-dotenv

Project Structure

Semantic-Search-and-RAG/
│
├── Document-Retrieval-Evaluation/
│   └── sample.pdf
│
└── Chat-with-Your-Notes/
    ├── chat-with-your-notes.py
    ├── test_results.md
    └── README.md

Installation

Install the required Python packages:

pip install pypdf sentence-transformers numpy python-dotenv groq

API Configuration

1. Create a ".env" file inside the "Chat-with-Your-Notes" folder.
2. Add your Groq API key:

GROQ_API_KEY=your_groq_api_key

3. Never upload your actual API key to GitHub.

Run the Project

Navigate to the "Chat-with-Your-Notes" folder and execute:

python chat-with-your-notes.py

Enter your questions when the application is ready.

Type "exit" to stop the application.

Sample Fallback Response

When the answer is not available in the PDF, the application returns:

"I could not find this in the document"

Testing

The application was tested using 10 questions, including supported and unsupported questions.

Refer to "test_results.md" (test_results.md) for the testing summary and results.

Future Improvements

- Support multiple PDF documents.
- Improve retrieval accuracy.
- Experiment with different chunk sizes.
- Improve answer evaluation and source verification.

Author

Asmitha Bisoi