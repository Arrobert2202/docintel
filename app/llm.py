import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

def call_llm(prompt: str) -> str:
    client = OpenAI()
    completion = client.chat.completions.create(
        model=os.environ.get("LLM_MODEL", "gpt-5.5"),
        messages=[{"role": "user", "content": prompt}],
    )
    return completion.choices[0].message.content