import os
import time
from fastapi import HTTPException, Request
from app.core.config import settings
from app.repositories.file_repo import FileRepository

class RateLimiter:
    def __init__(self):
        self.limit = settings.RATE_LIMIT_PER_MINUTE
        self.storage_dir = "data/rate_limits"

    def check(self, client_ip: str):
        os.makedirs(self.storage_dir, exist_ok=True)
        filepath = os.path.join(self.storage_dir, f"{client_ip}.json")
        data = FileRepository.read_json(filepath) or {"count": 0, "reset": int(time.time()) + 60}

        now = int(time.time())
        if now >= data["reset"]:
            data = {"count": 1, "reset": now + 60}
        else:
            if data["count"] >= self.limit:
                raise HTTPException(status_code=429, detail="Too many requests. Please wait a minute.")
            data["count"] += 1

        FileRepository.write_json(filepath, data)
        return True