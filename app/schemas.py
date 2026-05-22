from pydantic import BaseModel, Field
from typing import Optional, Dict

class TaskCreate(BaseModel):
    title: str = Field(..., min_length=3, max_length=80)
    description: Optional[str] = None
    status: str = "todo"
    priority: int = Field(..., ge=1, le=5)

class TaskOut(BaseModel):
    id: int
    title: str
    description: Optional[str]
    status: str
    priority: int
    owner_id: int

class TaskStatusUpdate(BaseModel):
    status: str

class UserOut(BaseModel):
    id: int
    role: str

class AdminStats(BaseModel):
    total_tasks: int
    by_status: Dict[str, int]