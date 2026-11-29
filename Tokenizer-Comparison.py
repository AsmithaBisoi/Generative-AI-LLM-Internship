"""
Tokenizer Comparison
Compare BPE, WordPiece, and SentencePiece
using the same sample corpus.
"""

import os
import tempfile
from tokenizers import Tokenizer
from tokenizers.models import BPE, WordPiece
from tokenizers.trainers import BpeTrainer, WordPieceTrainer
from tokenizers.pre_tokenizers import Whitespace
import sentencepiece as spm


# 1. Sample Corpus (same data for all tokenizers)

corpus = [
    "Generative AI is transforming the world.",
    "Natural Language Processing helps computers understand language.",
    "Large Language Models generate human-like text.",
    "Tokenization divides text into smaller units called tokens.",
    "Machine learning is an important part of artificial intelligence.",
    "Deep learning uses neural networks to process information.",
    "Transformers use attention mechanisms to understand context.",
    "Python is widely used for artificial intelligence applications.",
    "Word embeddings represent words as numerical vectors.",
    "Prompt engineering helps improve language model responses.",
    "Generative AI can create text, images, and other content.",
    "Natural language processing is used in chatbots.",
    "Language models learn patterns from large text datasets.",
    "Tokenizers convert sentences into smaller pieces.",
    "Artificial intelligence is changing many industries."
]

# 2. Prepare temporary directory

temp_dir = tempfile.mkdtemp()
corpus_file = os.path.join(temp_dir, "corpus.txt")

with open(corpus_file, "w", encoding="utf-8") as file:
    file.write("\n".join(corpus))


# 3. Train BPE Tokenizer

print("\n========== BPE TOKENIZER ==========")

bpe_tokenizer = Tokenizer(BPE(unk_token="[UNK]"))
bpe_tokenizer.pre_tokenizer = Whitespace()

bpe_trainer = BpeTrainer(
    vocab_size=100,
    min_frequency=1,
    special_tokens=["[UNK]"]
)

bpe_tokenizer.train_from_iterator(corpus, trainer=bpe_trainer)


# 4. Train WordPiece Tokenizer

print("\n========== WORDPIECE TOKENIZER ==========")

wordpiece_tokenizer = Tokenizer(WordPiece(unk_token="[UNK]"))
wordpiece_tokenizer.pre_tokenizer = Whitespace()

wordpiece_trainer = WordPieceTrainer(
    vocab_size=100,
    min_frequency=1,
    special_tokens=["[UNK]"]
)

wordpiece_tokenizer.train_from_iterator(
    corpus, trainer=wordpiece_trainer
)


# 5. Train SentencePiece Tokenizer

print("\n========== SENTENCEPIECE TOKENIZER ==========")

model_prefix = os.path.join(temp_dir, "sentencepiece_model")

spm.SentencePieceTrainer.train(
    input=corpus_file,
    model_prefix=model_prefix,
    vocab_size=100,
    model_type="unigram",
    character_coverage=1.0,
    unk_id=0,
    bos_id=-1,
    eos_id=-1,
    pad_id=-1,
    hard_vocab_limit=False
)

sentencepiece_tokenizer = spm.SentencePieceProcessor(
    model_file=model_prefix + ".model"
)


# 6. Compare all tokenizers on the same text

test_text = "Generative AI helps computers understand human language."

print("\n========== TOKENIZATION COMPARISON ==========")
print("Original Text:", test_text)

# BPE
bpe_output = bpe_tokenizer.encode(test_text).tokens

# WordPiece
wordpiece_output = wordpiece_tokenizer.encode(test_text).tokens

# SentencePiece
sentencepiece_output = sentencepiece_tokenizer.encode(
    test_text, out_type=str
)


# 7. Display Results

results = {
    "BPE": bpe_output,
    "WordPiece": wordpiece_output,
    "SentencePiece (Unigram)": sentencepiece_output
}

for name, tokens in results.items():
    print("\nTokenizer:", name)
    print("Tokens:", tokens)
    print("Token Count:", len(tokens))


# 8. Final Comparison

print("\n========== FINAL SUMMARY ==========")

for name, tokens in results.items():
    print(f"{name}: {len(tokens)} tokens")

print("\nTokenizer comparison completed successfully!")
