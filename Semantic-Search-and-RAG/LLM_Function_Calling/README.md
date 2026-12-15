LLM Function Calling with External API

Project Overview

This project demonstrates function calling using a Large Language Model (LLM) integrated with a real external weather API.

The application uses Groq and Python to allow an LLM to select and execute a Python function to retrieve current weather information for a requested city.

Technologies Used

- Python
- Groq API
- OpenAI GPT-OSS-20B (via Groq)
- Open-Meteo Weather API
- Requests
- Google Colab

Features

- LLM-powered function calling.
- Automatic tool selection by the LLM.
- Python function execution.
- External weather API integration.
- Real-time weather data retrieval.
- Natural-language weather responses.

Project Workflow

1. Configure the Groq API key securely using Google Colab Secrets.
2. Initialize the Groq LLM client.
3. Create a Python function to retrieve weather information.
4. Connect to the Open-Meteo geocoding API to find city coordinates.
5. Retrieve current weather information using the Open-Meteo API.
6. Register the Python function as an LLM tool.
7. Allow the LLM to request the function automatically.
8. Execute the function using the arguments provided by the LLM.
9. Send the API result back to the LLM.
10. Generate a natural-language response.

API Used

Open-Meteo API

- Geocoding API: https://geocoding-api.open-meteo.com/
- Weather API: https://api.open-meteo.com/

No separate weather API key is required.

Testing

The weather function was successfully tested with:

- Hyderabad, India
- Mumbai, India

The LLM successfully requested the weather function, Python executed it, and the external API returned weather data.

Project Files

- "LLM_Function_Calling_External_API.ipynb" – Complete implementation and execution.

Result

Successfully implemented an LLM-based function-calling workflow that connects Python functions with an external API and generates readable responses from the retrieved data.

Security

The Groq API key is stored securely in Google Colab Secrets and is not included in the project files.