import random
from collections import defaultdict, Counter

# Training data
training_text = """
asmitha
ananya
arjun
rahul
priya
kavya
sneha
rohan
"""

# Build a character-level bigram model
model = defaultdict(Counter)

for name in training_text.split():
    text = "^" + name.lower() + "$"

    for i in range(len(text) - 1):
        current_char = text[i]
        next_char = text[i + 1]
        model[current_char][next_char] += 1


def generate_name(max_length=15):
    current_char = "^"
    result = ""

    while len(result) < max_length:
        possible_chars = model[current_char]

        if not possible_chars:
            break

        characters = list(possible_chars.keys())
        frequencies = list(possible_chars.values())

        next_char = random.choices(
            characters,
            weights=frequencies
        )[0]

        if next_char == "$":
            break

        result += next_char
        current_char = next_char

    return result


print("Character-Level Language Model")
print("--------------------------------")

for i in range(10):
    print(generate_name())