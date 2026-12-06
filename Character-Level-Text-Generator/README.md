# Character-Level Text Generator

## Project Overview

This project implements a character-level bigram language model using Python.

The model learns character patterns from *Alice's Adventures in Wonderland*, a public-domain book from Project Gutenberg, and generates new text samples.

## Objectives

- Prepare a public-domain text dataset.
- Create a character vocabulary.
- Implement character-level encoding and decoding.
- Split the dataset into training and validation sets.
- Train a bigram language model.
- Calculate training and validation loss.
- Generate text samples before and after training.
- Understand the concept of self-attention.

## Technologies Used

- Python
- Jupyter Notebook
- Pickle
- Python Standard Libraries

## Dataset

**Alice's Adventures in Wonderland**

Source: Project Gutenberg, eBook #11

https://www.gutenberg.org/cache/epub/11/pg11.txt

## Project Implementation

1. Dataset preparation and loading.
2. Character vocabulary creation.
3. Character encoding and decoding.
4. 90% training and 10% validation split.
5. Character-level bigram model training.
6. Training and validation loss calculation.
7. Generation of ten text samples.
8. Conceptual introduction to self-attention.

## Training Results

- Vocabulary size: 85 characters
- Training split: 90%
- Validation split: 10%
- Training loss: 2.40999
- Validation loss: 2.8694
- Generated samples: 10

## Project Files

| File | Description |
|---|---|
| character_level_lm.py | Main Python implementation |
| character_level_lm.ipynb | Training notebook |
| character_level_lm_backup.py | Backup of original Python code |
| alice_in_wonderland.txt | Training dataset |
| bigram_model.pkl | Saved trained model |
| training_results.txt | Training and validation results |
| generated_samples.txt | Ten generated samples |

## How to Run

Install the required package:

```bash
python -m pip install certifi
```

Run the Python program:

```bash
python character_level_lm.py
```

Open `character_level_lm.ipynb` in Jupyter Notebook or VS Code to view and execute the training steps.

## Self-Attention Concept

Self-attention is a mechanism used in Transformer models. It helps a model identify relationships between different tokens in a sequence.

This project uses a simple bigram model and does not implement self-attention. The concept is included as a theoretical introduction.

## Project Status

Implementation and notebook execution completed successfully.

The model generates character-level text samples using learned bigram frequencies.