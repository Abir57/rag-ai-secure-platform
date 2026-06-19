from fastapi import APIRouter, Depends, HTTPException
from app.core.dependencies import get_current_user

router = APIRouter()

def admin_only(user):
    if user.role != "admin":
        raise HTTPException(status_code=403, detail="Admin only")
    return user

@router.get("/admin/users")
def get_users(user = Depends(get_current_user)):
    user = admin_only(user)
    return {"message": "Welcome admin"}