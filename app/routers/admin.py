from fastapi import APIRouter, Depends, HTTPException
from app.schemas import AdminStats
from app.dependencies import require_admin, get_storage, TaskStorage

router = APIRouter(prefix="/admin", tags=["admin"])

@router.get("/stats", response_model=AdminStats)
def get_stats(current_user: dict = Depends(require_admin), storage: TaskStorage = Depends(get_storage)):
    return storage.get_stats()

@router.delete("/tasks/{task_id}", status_code=204)
def admin_delete_task(task_id: int, current_user: dict = Depends(require_admin), storage: TaskStorage = Depends(get_storage)):
    if not storage.delete(task_id):
        raise HTTPException(status_code=404, detail="Task not found")