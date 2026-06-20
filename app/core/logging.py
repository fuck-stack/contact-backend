import logging
import sys
import os
from app.core.config import settings

# Создаём папку data, если её нет
os.makedirs("data", exist_ok=True)

def setup_logging():
    logger = logging.getLogger()
    logger.setLevel(settings.LOG_LEVEL)

    # Формат
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')

    # Консоль
    console = logging.StreamHandler(sys.stdout)
    console.setLevel(settings.LOG_LEVEL)
    console.setFormatter(formatter)
    logger.addHandler(console)

    # Файл
    file_handler = logging.FileHandler('data/requests.log', encoding='utf-8')
    file_handler.setLevel(settings.LOG_LEVEL)
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    return logger

logger = setup_logging()