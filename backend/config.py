import yaml
import os
from dotenv import load_dotenv

load_dotenv()

def load_config(path: str = "configs/settings.yaml") -> dict:
    with open(path, "r") as f:
        return yaml.safe_load(f)

config = load_config()
