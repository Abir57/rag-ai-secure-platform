import requests

def ask_llama(context: str, question: str):
    prompt = f"""
You are a helpful AI assistant.

Context:
{context}

Question:
{question}

Answer clearly:
"""

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3",
            "prompt": prompt,
            "stream": False
        }
    )

    return response.json()["response"]