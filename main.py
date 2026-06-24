import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from database.init_db import init_db
from backend.config import config
import uvicorn

print("=" * 40)
print("  PrivacyGPT Starting...")
print("=" * 40)

init_db()

uvicorn.run(
    "backend.api.app:app",
    host=config["server"]["host"],
    port=config["server"]["port"],
    reload=False
)
