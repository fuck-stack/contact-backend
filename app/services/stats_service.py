import os
from datetime import datetime
from app.repositories.file_repo import FileRepository

STATS_FILE = "data/stats.json"

class StatsService:
    def add_record(self, data, sentiment):
        stats = FileRepository.read_json(STATS_FILE) or {"records": []}
        stats["records"].append({
            "timestamp": datetime.now().isoformat(),
            "email": data.email,
            "sentiment": sentiment.get("sentiment", "unknown"),
            "score": sentiment.get("score", 0)
        })
        FileRepository.write_json(STATS_FILE, stats)

    def get_metrics(self):
        stats = FileRepository.read_json(STATS_FILE) or {"records": []}
        total = len(stats["records"])
        # Можно добавить больше метрик, если нужно
        return {"total_contacts": total}