
# GPT-2 Fine-Tuning with LoRA

## Project Overview
Fine-tuned the GPT-2 language model using Low-Rank Adaptation (LoRA)
on a custom Generative AI question-and-answer dataset.

## Technologies
- Python
- PyTorch
- Hugging Face Transformers
- Hugging Face PEFT
- Google Colab
- GPT-2
- LoRA

## Dataset
A custom dataset containing 12 Generative AI and LLM question-answer examples.

## Training
- Base model: GPT-2
- Fine-tuning: LoRA
- Epochs: 30
- Trainable parameters: 294,912
- Total parameters: 124,734,720

## Evaluation
The model generated answers to test questions.
Some answers were partially relevant, while others were inaccurate.
This demonstrates the need for further dataset improvements and evaluation.

## Output
The trained LoRA adapter is included in this project.
See training_results.json for experiment details.
