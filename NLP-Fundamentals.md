# NLP Fundamentals

## 1. Introduction to Natural Language Processing (NLP)

Natural Language Processing (NLP) is a field of Artificial Intelligence that enables computers to understand, interpret, process and generate human language.

NLP helps machines communicate with humans using languages such as English, Hindi and Telugu.

### Applications of NLP

- Chatbots and virtual assistants
- Language translation
- Sentiment analysis
- Text summarization
- Speech recognition
- Spam email detection
- Question answering systems

## 2. What is Tokenization?

Tokenization is the process of breaking text into smaller units called tokens.

A token can be:
- A complete word
- A part of a word
- A character
- A punctuation mark

### Example

Input sentence:

"Generative AI is transforming technology."

Possible word-level tokens:

["Generative", "AI", "is", "transforming", "technology", "."]

The exact tokens depend on the tokenizer being used.

### Types of Tokenization

**1. Word Tokenization**

Divides a sentence into individual words.

Example:

"AI is useful"

Output:

["AI", "is", "useful"]

**2. Character Tokenization**

Divides text into individual characters.

Example:

"AI"

Output:

["A", "I"]

**3. Subword Tokenization**

Divides words into smaller meaningful or frequently occurring pieces.

This is commonly used in modern language models because it helps handle unfamiliar words.

### Importance of Tokenization

- Converts text into units that models can process.
- Helps handle different words and languages.
- Supports efficient text processing.
- Forms an important part of language model input processing.

## 3. What are Embeddings?

Embeddings are numerical representations of words, sentences or other data.

Machine learning models work with numerical values. Embeddings help represent language as vectors so that models can process relationships and similarities between words or text.

### Example

Words with related meanings may have similar vector representations.

For example:

- King
- Queen
- Prince
- Princess

Their embeddings can capture semantic relationships.

### Why are Embeddings Important?

- Represent language in numerical form.
- Help identify similarities between words.
- Support semantic search.
- Improve information retrieval.
- Help language models process meaning and relationships.

## 4. Understanding Word2Vec

Word2Vec is a technique used to learn word embeddings from large collections of text.

It was introduced by researchers at Google and learns word representations by examining the context in which words appear.

### Main Word2Vec Approaches

**1. Continuous Bag of Words (CBOW)**

CBOW predicts a target word using the surrounding context words.

Example:

"The cat is ___ on the mat."

The model uses surrounding words to predict a missing word.

**2. Skip-Gram**

Skip-Gram predicts surrounding context words using a given target word.

Example:

Given the word "cat", the model tries to predict related surrounding words such as "the", "is" and "mat", depending on the training sentence.

### Applications of Word2Vec

- Word similarity
- Text classification
- Recommendation systems
- Natural language processing tasks
- Semantic analysis

## 5. Contextual Representations

Contextual representations are numerical representations of words that consider the surrounding words and their context.

Unlike traditional static word embeddings, contextual representations can assign different representations to the same word depending on its usage.

### Example

Consider the word "bank":

Sentence 1:
"I deposited money in the bank."

Sentence 2:
"We sat near the river bank."

The word "bank" has different meanings in these two sentences.

A contextual language model considers the surrounding words to understand the intended meaning.

### Static vs Contextual Embeddings

| Static Embeddings | Contextual Embeddings |
|---|---|
| A word generally has one fixed vector | A word can have different vectors depending on context |
| Word2Vec is an example | BERT is an example |
| Does not fully capture context-dependent meaning | Captures surrounding context |

## 6. Difference Between Tokenization and Embeddings

| Tokenization | Embeddings |
|---|---|
| Splits text into tokens | Converts text units into vectors |
| Produces tokens | Produces numerical representations |
| Prepares text for model processing | Helps models represent semantic information |

## 7. Real-World Applications of NLP

**Healthcare:**
NLP helps process medical documents and extract relevant information.

**Education:**
NLP supports automated feedback, language learning and educational chatbots.

**Business:**
Companies use NLP to analyze customer feedback and support communication.

**E-commerce:**
NLP helps with product search, customer reviews and recommendation systems.

**Customer Support:**
Chatbots use NLP to understand customer questions and provide responses.

## 8. Conclusion

Natural Language Processing plays an important role in Artificial Intelligence by helping computers understand and process human language.

Tokenization converts text into smaller units, embeddings represent language numerically, Word2Vec learns word relationships, and contextual representations help models understand words based on their surrounding context.

These concepts provide the foundation for understanding modern Large Language Models and Transformer-based architectures.

## 9. What I Learned

Through this topic, I understood:

- The fundamentals of Natural Language Processing.
- How tokenization breaks text into smaller units.
- How embeddings represent words as numerical vectors.
- How Word2Vec learns word relationships.
- The difference between CBOW and Skip-Gram.
- How contextual representations understand words based on context.
- The importance of NLP in modern AI applications.
