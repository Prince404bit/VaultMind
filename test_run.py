import requests

API = "http://127.0.0.1:8000"
HEADERS = {"X-API-Key": "local-dev-key-001"}

# Step 1: Upload document
print("Uploading test_doc.txt...")
with open("test_doc.txt", "rb") as f:
    res = requests.post(f"{API}/documents/upload", headers=HEADERS, files={"file": f})
print("Upload response:", res.json())

# Step 2: Ask a question
print("\nAsking question...")
res = requests.post(
    f"{API}/chat/query",
    headers={**HEADERS, "Content-Type": "application/json"},
    json={"question": "What is RAM?"}
)
data = res.json()
print("Answer:", data.get("answer"))
print("Confidence:", data.get("confidence_score"))
print("Sources:", data.get("sources"))
