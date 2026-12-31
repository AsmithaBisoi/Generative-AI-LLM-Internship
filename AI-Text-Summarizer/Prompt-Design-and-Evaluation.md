GENERATIVE AI AND LANGUAGE MODEL FUNDAMENTALS

Prompt Design and Evaluation

1. Introduction

Prompt engineering is the process of designing clear and effective instructions for Generative AI models. A well-designed prompt helps an AI model understand the user's requirements and generate relevant, accurate, and useful responses.

2. Fundamental Concepts

2.1 Tokens

Tokens are small units of text processed by a language model. A token can be a word, part of a word, or punctuation mark.

2.2 Context Window

A context window is the maximum amount of text, measured in tokens, that a language model can process at one time. It includes the input prompt and relevant conversation or generated content.

2.3 Inference

Inference is the process through which a trained AI model uses an input prompt to generate a response or prediction.

2.4 Hallucinations

Hallucinations occur when an AI model generates information that sounds convincing but is incorrect, unsupported, or fabricated. Clear instructions and reliable source information can help reduce hallucinations.

3. Prompt Design for Different Tasks

3.1 Summarization Prompt

Prompt:

Summarize the following text in approximately 100 words. Include the main ideas and important facts. Do not introduce information that is not present in the original text.

3.2 Information Extraction Prompt

Prompt:

Extract the person's name, email address, phone number, and organization from the given text. Present the information in a structured table. If any information is missing, write "Not provided."

3.3 Classification Prompt

Prompt:

Classify the following customer feedback into one of these categories: Positive, Negative, or Neutral. Provide the category and one short reason based only on the given feedback.

3.4 Question Answering Prompt

Prompt:

Answer the question using only the information provided in the passage. Give a clear and concise answer. If the answer is not available in the passage, respond with "The information is not provided."

4. Basic Prompts vs Improved Prompts

The following ten examples demonstrate how specific instructions improve prompt quality.

No.| Task| Basic Prompt| Improved Prompt
1| Summarization| Summarize this text.| Summarize the text in 5 bullet points, preserving the main facts.
2| Extraction| Find details.| Extract names, dates, and locations into a table. Use "Not provided" for missing details.
3| Classification| Classify this text.| Classify the text as Positive, Negative, or Neutral and give one reason.
4| Question Answering| Answer this question.| Answer using only the supplied passage. If the answer is missing, say so.
5| Explanation| Explain Python.| Explain Python to a beginner using simple language and two practical examples.
6| Translation| Translate this.| Translate the given paragraph into English while preserving its original meaning and tone.
7| Email Writing| Write an email.| Write a professional email requesting an interview update in a polite tone, under 120 words.
8| Comparison| Compare AI and ML.| Compare Artificial Intelligence and Machine Learning in a table with definitions, differences, and examples.
9| Data Analysis| Analyze this data.| Identify the main trends in the supplied data and present three observations without inventing values.
10| Content Generation| Write about cybersecurity.| Write a beginner-friendly explanation of cybersecurity covering its meaning, importance, and three safety practices.

5. Prompt Evaluation

Prompt evaluation checks whether an AI model follows instructions and produces correct and relevant responses.

5.1 Evaluation Criteria

- Correctness: Is the response factually accurate?
- Relevance: Does the response answer the actual question?
- Instruction Following: Does it follow the requested format, length, and conditions?
- Clarity: Is the response easy to understand?
- Completeness: Does it include all required information?

5.2 Common Prompting Errors

1. Ambiguous instructions can produce irrelevant responses.
2. Missing context can lead to incomplete answers.
3. Complex prompts may cause the model to overlook important requirements.
4. Incorrect assumptions in a prompt can produce misleading results.
5. Unclear output formats can make responses difficult to use.

5.3 Basic and Improved Prompt Evaluation

Basic prompts often produce general answers because they contain fewer instructions.

Improved prompts provide context, specific requirements, and expected output formats. They can improve relevance and instruction following, although they do not guarantee factual accuracy.

5.4 Practical Prompt Evaluation

Test Task: Text Summarization

Original Text:
Python is a high-level programming language. It is widely used in web development, automation, data science, and artificial intelligence. Python is popular because its syntax is easy to read and understand.

Basic Prompt:
Summarize this text.

Basic Prompt Output:
Python is a readable, high-level language used for web development, automation, data science, and AI.

Improved Prompt:
Summarize the text in exactly 3 bullet points. Preserve all important facts and use simple language. Do not add information that is not present in the original text.

Improved Prompt Output:

- Python is a high-level programming language.
- It is widely used in web development, automation, data science, and artificial intelligence.
- It is popular because its syntax is easy to read and understand.

Evaluation Results:

Criteria| Basic Prompt| Improved Prompt
Correctness| Good| Good
Relevance| Good| Good
Instruction Following| Partial| Excellent
Output Format| Paragraph| 3 bullet points
Completeness| Good| Good

Observation: Both prompts produced factually correct summaries. The improved prompt followed the requested format more accurately and preserved all important details. This demonstrates how specific instructions improve output quality.

6. Prompting vs RAG vs Fine-Tuning

6.1 Prompting

Prompting provides instructions and context to an existing AI model to guide its response.

Example: Asking an AI model to summarize a paragraph in five bullet points.

Use when: The task can be completed through clear instructions without additional external knowledge.

6.2 Retrieval-Augmented Generation (RAG)

RAG retrieves relevant information from external documents or knowledge sources and supplies it to a language model to generate a grounded response.

Example: A document-based assistant answering questions from uploaded study materials.

Use when: The model needs information from specific documents or an external knowledge base.

6.3 Fine-Tuning

Fine-tuning involves further training a pre-trained model on a specialized dataset to adapt its behaviour or performance for a particular task.

Example: Adapting a language model using domain-specific question-and-answer examples.

Use when: A model needs more consistent task-specific behaviour that cannot be achieved adequately through prompting alone.

6.4 Comparison Table

Feature| Prompting| RAG| Fine-Tuning
Main purpose| Guide model responses| Provide external information| Adapt model behaviour
External documents| Not required| Usually required| Used during training
Model training| No| No| Yes
Knowledge updates| Change the prompt or context| Update the knowledge source| May require further training
Example| Text summarization| Document question answering| Domain-specific language tasks

7. Best Practices for Effective Prompting

- Use clear and specific instructions.
- Provide sufficient context.
- Mention the expected output format.
- Include examples when necessary.
- Avoid ambiguous language.
- Ask the model not to invent missing information.
- Review generated responses for factual accuracy.

8. Conclusion

Prompt engineering is an important skill in Generative AI because it helps users communicate effectively with language models. Understanding tokens, context windows, inference, and hallucinations provides a foundation for working with large language models.

The comparison of basic and improved prompts demonstrates the importance of clear instructions. Prompting, RAG, and fine-tuning serve different purposes and can be selected according to the requirements of an AI application.