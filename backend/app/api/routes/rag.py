from fastapi import APIRouter
from pydantic import BaseModel
from app.rag.chain import rag_chat

router = APIRouter(prefix="/rag")

class ChatRequest(BaseModel):
    question: str

@router.post("/chat")
def chat(data: ChatRequest):
    return {
        "answer": rag_chat(data.question)
    }