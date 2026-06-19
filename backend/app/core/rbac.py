from fastapi import HTTPException

def require_roles(allowed_roles: list):
    def wrapper(user):
        if user.role not in allowed_roles:
            raise HTTPException(status_code=403, detail="Forbidden")
        return user
    return wrapper