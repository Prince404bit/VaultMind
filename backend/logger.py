import os
from loguru import logger
from backend.config import config

os.makedirs("logs", exist_ok=True)

log_level = config["logging"]["level"]
log_file  = config["logging"]["log_file"]

logger.add(log_file, level=log_level, rotation="10 MB", retention="7 days")

def get_logger(name: str):
    return logger.bind(module=name)
