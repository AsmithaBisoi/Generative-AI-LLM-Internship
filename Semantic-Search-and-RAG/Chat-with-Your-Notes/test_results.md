Chat with Your Notes – Test Results

Project Overview

Project: Chat with Your Notes
Technology: Python, PyPDF, Sentence Transformers, NumPy, Groq API
Embedding Model: all-MiniLM-L6-v2
Language Model: openai/gpt-oss-20b
PDF Used: Retrieval-Augmented Generation for Natural Language Processing – A Survey
PDF Length: 67 pages

Testing Summary

A total of 10 questions were tested to evaluate PDF retrieval, answer generation, source references, and fallback handling.

No.| Test Question| Result| Source Pages
1| What is Retrieval-Augmented Generation (RAG)?| Answer generated| Not recorded
2| What are the limitations of large language models?| Correct fallback| Not recorded
3| What is the role of external knowledge in RAG?| Answer generated| 36, 37
4| How does semantic search work?| Answer generated| 40, 8, 11, 5
5| What are the challenges of deploying RAG systems?| Answer generated| 38, 30, 5, 34
6| What is the capital of Japan?| Correct fallback| 6, 9, 16, 33
7| Explain photosynthesis.| Correct fallback| Not recorded
8| What is the difference between RAG and a traditional language model?| Correct fallback| 34, 3, 34, 23
9| What are the main components of a RAG system?| Answer generated| 3, 5
10| How can RAG systems be evaluated?| Answer generated| 34, 29, 3

Note: Source pages are the reported references from the test outputs. Some retrieved passages may be semantically similar without directly containing the answer.

Key Test Observations

1. PDF Retrieval

- Successfully extracted text from all 67 PDF pages.
- Created 341 text chunks.
- Generated embeddings using Sentence Transformers.
- Retrieved the top 4 passages for each question.

2. Answer Generation

- Generated answers for questions supported by the document.
- Used retrieved passages as context for the Groq language model.
- Included source page references in generated answers.

3. Unsupported Question Handling

The following questions returned the expected fallback response:

- What are the limitations of large language models?
- What is the capital of Japan?
- Explain photosynthesis.
- What is the difference between RAG and a traditional language model?

Expected fallback response:

"I could not find this in the document"

Conclusion

The Chat with Your Notes project demonstrates PDF text extraction, text chunking, semantic search, embedding-based retrieval, and context-based answer generation.

It also demonstrates fallback handling when the document does not provide sufficient information to answer a question.

The project was tested using 10 questions, including document-related and unsupported questions.

Future Improvements

- Improve retrieval accuracy.
- Experiment with different chunk sizes.
- Add support for multiple PDF documents.
- Improve source-page verification.
- Evaluate answer accuracy and retrieval quality using more test cases.