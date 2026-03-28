import os
from dotenv import load_dotenv
import openai

load_dotenv()

openai.api_key = os.getenv("OPENAI_API_KEY")

def chat_llm(prompt, history):
    try:
        messages = history + [{"role": "user", "content": prompt}]

        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=messages
        )

        return response["choices"][0]["message"]["content"]

    except Exception as e:
        return f"Error: {str(e)}"
