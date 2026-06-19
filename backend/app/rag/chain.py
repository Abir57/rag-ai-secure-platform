from app.rag.vectorstore import search
import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3"


def rag_chat(question: str):

    # 1. retrieve docs
    result = search(question, k=5)

    docs = result.get("documents", [])

    # 2. clean + safe context
    context = "\n\n".join(
        str(doc) for doc in docs if doc
    )[:3000]

    # 3. advanced prompt (RAG strict mode)
    prompt = f"""
You are a high-precision RAG system.

STRICT RULES:
- Answer ONLY using the context
- If information is missing, say: "I don't know based on the provided context"
- Do NOT hallucinate
- Be short and precise

CONTEXT:
{context}

QUESTION:
{question}

ANSWER:
"""

    # 4. call LLM (Ollama)
    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL_NAME,
                "prompt": prompt,
                "stream": False,
                "temperature": 0.2
            },
            timeout=60
        )

        response.raise_for_status()
        data = response.json()

        return data.get("response", "No response")

    except Exception as e:
        return f"LLM Error: {str(e)}"