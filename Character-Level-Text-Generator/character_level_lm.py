import urllib.request
import pickle
import math
import random
import ssl
import certifi
from pathlib import Path
from collections import defaultdict, Counter

# Secure SSL certificate configuration
SSL_CONTEXT = ssl.create_default_context(
    cafile=certifi.where()
)

# Project paths
BASE_DIR = Path(__file__).resolve().parent
DATASET_PATH = BASE_DIR / "alice_in_wonderland.txt"
MODEL_PATH = BASE_DIR / "bigram_model.pkl"
RESULTS_PATH = BASE_DIR / "training_results.txt"
SAMPLES_PATH = BASE_DIR / "generated_samples.txt"

DATASET_URL = "https://www.gutenberg.org/cache/epub/11/pg11.txt"
random.seed(42)


# 1. Download a public-domain dataset
def download_dataset():
    if not DATASET_PATH.exists():
        print("Downloading public-domain text dataset...")

        request = urllib.request.Request(
            DATASET_URL,
            headers={"User-Agent": "CharacterLevelLM/1.0"}
        )

        with urllib.request.urlopen(
            request,
            timeout=60,
            context=SSL_CONTEXT
        ) as response:
            text = response.read().decode("utf-8-sig")

        DATASET_PATH.write_text(text, encoding="utf-8")

    text = DATASET_PATH.read_text(encoding="utf-8")
    print(f"Dataset loaded: {len(text)} characters")

    return text


# 2. Character vocabulary and tokenization
def create_vocabulary(text):
    vocabulary = sorted(set(text))

    char_to_id = {
        char: index for index, char in enumerate(vocabulary)
    }

    id_to_char = {
        index: char for char, index in char_to_id.items()
    }

    return vocabulary, char_to_id, id_to_char


def encode(text, char_to_id):
    return [char_to_id[char] for char in text]


def decode(tokens, id_to_char):
    return "".join(id_to_char[token] for token in tokens)


# 3. Split dataset into training and validation
def split_dataset(text):
    split_index = int(len(text) * 0.90)

    return text[:split_index], text[split_index:]


# 4. Train a character-level bigram model
def train_bigram_model(train_text, vocabulary):
    counts = defaultdict(Counter)

    for index in range(len(train_text) - 1):
        current_char = train_text[index]
        next_char = train_text[index + 1]

        counts[current_char][next_char] += 1

    return counts


# 5. Calculate average cross-entropy loss
def calculate_loss(text, counts, vocabulary):
    total_loss = 0
    total_pairs = 0
    vocab_size = len(vocabulary)

    for index in range(len(text) - 1):
        current_char = text[index]
        next_char = text[index + 1]

        next_counts = counts.get(current_char, Counter())

        count = next_counts.get(next_char, 0)
        total_count = sum(next_counts.values())

        # Add-one smoothing avoids zero probabilities
        probability = (
            (count + 1) / (total_count + vocab_size)
        )

        total_loss -= math.log(probability)
        total_pairs += 1

    if total_pairs == 0:
        return 0

    return total_loss / total_pairs


# 6. Generate text using the model
def generate_text(counts, vocabulary, length=100):
    current_char = random.choice(vocabulary)
    result = current_char

    for _ in range(length - 1):
        next_counts = counts.get(current_char, Counter())

        if not next_counts:
            current_char = random.choice(vocabulary)
        else:
            characters = list(next_counts.keys())
            weights = list(next_counts.values())

            current_char = random.choices(
                characters,
                weights=weights
            )[0]

        result += current_char

    return result


# 7. Main training process
def main():
    print("\nCHARACTER-LEVEL BIGRAM LANGUAGE MODEL")
    print("-------------------------------------")

    text = download_dataset()

    vocabulary, char_to_id, id_to_char = create_vocabulary(text)

    print(f"Vocabulary size: {len(vocabulary)}")

    encoded_text = encode(text, char_to_id)
    decoded_text = decode(encoded_text, id_to_char)

    print(
        "Encoding and decoding:",
        "Successful" if decoded_text == text else "Failed"
    )

    train_text, validation_text = split_dataset(text)

    print(f"Training characters: {len(train_text)}")
    print(f"Validation characters: {len(validation_text)}")

    print("\nSamples BEFORE training:")

    empty_model = defaultdict(Counter)

    for number in range(1, 4):
        sample = generate_text(empty_model, vocabulary, 60)
        print(f"{number}. {sample}")

    print("\nTraining bigram model...")

    model = train_bigram_model(train_text, vocabulary)

    training_loss = calculate_loss(
        train_text, model, vocabulary
    )

    validation_loss = calculate_loss(
        validation_text, model, vocabulary
    )

    print(f"Training loss: {training_loss:.4f}")
    print(f"Validation loss: {validation_loss:.4f}")

    print("\nSamples AFTER training:")

    generated_samples = []

    for number in range(1, 11):
        sample = generate_text(model, vocabulary, 100)

        generated_samples.append(sample)

        print(f"{number}. {sample}")

    # Save trained model
    model_data = {
        "counts": dict(model),
        "vocabulary": vocabulary,
        "char_to_id": char_to_id,
        "id_to_char": id_to_char,
        "training_loss": training_loss,
        "validation_loss": validation_loss
    }

    with open(MODEL_PATH, "wb") as file:
        pickle.dump(model_data, file)

    # Save training results
    with open(RESULTS_PATH, "w", encoding="utf-8") as file:
        file.write("Character-Level Bigram Language Model\n")
        file.write("Dataset: Alice's Adventures in Wonderland\n")
        file.write("Source: Project Gutenberg, eBook #11\n")
        file.write("Training split: 90%\n")
        file.write("Validation split: 10%\n")
        file.write(f"Vocabulary size: {len(vocabulary)}\n")
        file.write(f"Training loss: {training_loss:.4f}\n")
        file.write(f"Validation loss: {validation_loss:.4f}\n\n")

        file.write("Ten generated samples:\n")

        for number, sample in enumerate(generated_samples, 1):
            file.write(f"{number}. {sample}\n\n")

    # Save generated samples separately
    with open(SAMPLES_PATH, "w", encoding="utf-8") as file:
        for number, sample in enumerate(generated_samples, 1):
            file.write(f"{number}. {sample}\n\n")

    print("\nFiles saved successfully:")
    print(DATASET_PATH.name)
    print(MODEL_PATH.name)
    print(RESULTS_PATH.name)
    print(SAMPLES_PATH.name)

    print("\nTraining completed!")


if __name__ == "__main__":
    main()