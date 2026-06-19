from fastapi import FastAPI
from app.core.database import Base, engine
from app.api.api import api_router

app = FastAPI(title="RAG Secure Platform")

Base.metadata.create_all(bind=engine)

app.include_router(api_router)

@app.get("/")
def root():
    return {"message": "RAG Backend Running"}