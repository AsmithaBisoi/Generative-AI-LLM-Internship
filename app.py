import os
from dotenv import load_dotenv
from groq import Groq

# Load API key
load_dotenv()

API_KEY = os.getenv("GROQ_API_KEY")

if not API_KEY:
    raise ValueError("Groq API key not found. Check your .env file.")

client = Groq(api_key=API_KEY)

# Prompt templates
PROMPTS = {
    "1": "You are a professional blog writer. Write engaging, informative blog articles.",
    "2": "You are a professional email writer. Draft clear and polite emails.",
    "3": "You are an expert programming tutor. Explain code in simple steps.",
    "4": "You are a social media content creator. Write engaging social media posts."
}

# Generate content using Groq
def generate_content(task, user_input, temperature):
    prompt = PROMPTS[task]

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {"role": "system", "content": prompt},
            {"role": "user", "content": user_input}
        ],
        temperature=temperature
    )

    return response.choices[0].message.content


# Main application
def main():
    print("\n===== AI WRITING ASSISTANT =====")
    print("1. Blog Writing")
    print("2. Email Drafting")
    print("3. Code Explanation")
    print("4. Social Media Posts")

    task = input("\nChoose an option (1-4): ")

    if task not in PROMPTS:
        print("Invalid option. Please choose between 1 and 4.")
        return

    user_input = input("\nEnter your topic or request: ")

    try:
        temperature = float(input("Enter temperature (0.0 to 1.0): "))

        if not 0.0 <= temperature <= 1.0:
            print("Temperature must be between 0.0 and 1.0.")
            return

        print("\nGenerating your content...\n")

        result = generate_content(task, user_input, temperature)

        print("===== GENERATED CONTENT =====")
        print(result)

    except ValueError:
        print("Please enter a valid temperature.")
    except Exception as error:
        print("Error:", error)


if __name__ == "__main__":
    main()