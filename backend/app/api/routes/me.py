from fastapi import APIRouter, Depends
from app.core.dependencies import get_current_user

router = APIRouter()

@router.get("/me")
def read_me(user = Depends(get_current_user)):
    return {
        "email": user.email,
        "role": user.role
    }