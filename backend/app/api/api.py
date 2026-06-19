from fastapi import APIRouter
from app.api.routes import auth, me, admin
from app.api.routes import rag
api_router = APIRouter()

api_router.include_router(auth.router, prefix="/auth", tags=["Auth"])
api_router.include_router(me.router, tags=["User"])
api_router.include_router(admin.router, tags=["Admin"])
api_router.include_router(rag.router, tags=["RAG"])
api_router.include_router(me.router, prefix="/me")
api_router.include_router(rag.router)