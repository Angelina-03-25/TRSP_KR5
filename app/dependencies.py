from fastapi import Header, HTTPException, Depends
from app.storage import TaskStorage

storage_instance = TaskStorage()

def get_storage() -> TaskStorage:
    return storage_instance

def get_current_user(x_user_id: str = Header(...), x_user_role: str = Header("user")) -> dict:
    try:
        user_id = int(x_user_id)
    except (ValueError, TypeError):
        raise HTTPException(status_code=401, detail="Invalid or missing X-User-Id")
    return {"id": user_id, "role": x_user_role}

def require_admin(current_user: dict = Depends(get_current_user)) -> dict:
    if current_user["role"] != "admin":
        raise HTTPException(status_code=403, detail="Not enough permissions")
    return current_user