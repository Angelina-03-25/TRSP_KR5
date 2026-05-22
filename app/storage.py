import threading

class TaskStorage:
    def __init__(self):
        self._tasks = {}
        self._id_counter = 0
        self._lock = threading.Lock()

    def create(self, task_data: dict) -> dict:
        with self._lock:
            self._id_counter += 1
            task = {"id": self._id_counter, **task_data}
            self._tasks[self._id_counter] = task
            return task

    def get(self, task_id: int) -> Optional[dict]:
        with self._lock:
            return self._tasks.get(task_id)

    def get_by_owner(self, owner_id: int, status: Optional[str] = None, min_priority: Optional[int] = None) -> list:
        with self._lock:
            tasks = [t for t in self._tasks.values() if t["owner_id"] == owner_id]
            if status:
                tasks = [t for t in tasks if t["status"] == status]
            if min_priority is not None:
                tasks = [t for t in tasks if t["priority"] >= min_priority]
            return tasks

    def update_status(self, task_id: int, new_status: str) -> Optional[dict]:
        with self._lock:
            if task_id in self._tasks:
                self._tasks[task_id]["status"] = new_status
                return self._tasks[task_id]
            return None

    def delete(self, task_id: int) -> bool:
        with self._lock:
            return self._tasks.pop(task_id, None) is not None

    def get_stats(self) -> dict:
        with self._lock:
            tasks = list(self._tasks.values())
            stats = {"total_tasks": len(tasks), "by_status": {}}
            for t in tasks:
                stats["by_status"][t["status"]] = stats["by_status"].get(t["status"], 0) + 1
            return stats

    def clear(self):
        with self._lock:
            self._tasks.clear()
            self._id_counter = 0