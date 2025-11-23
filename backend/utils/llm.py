import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

API_KEY = os.getenv("GROQ_API_KEY")
MODEL = os.getenv("GROQ_MODEL", "llama-3.1-8b-instant")

client = Groq(api_key=API_KEY)

def call_llm(messages, temperature=0.2, max_tokens=500):
    """
    messages: [
        {"role": "system", "content": "..."},
        {"role": "user", "content": "..."}
    ]
    """
    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        temperature=temperature,
        max_tokens=max_tokens
    )
    return response.choices[0].message.content
