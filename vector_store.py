import hashlib
import json
import os

CACHE_DIR = "outputs/cache"
os.makedirs(CACHE_DIR, exist_ok=True)

def create_query_hash(ui_text, requirement_id):
    return hashlib.sha256(
        (ui_text + requirement_id).encode("utf-8")
    ).hexdigest()

def _cache_path(query_hash):
    return os.path.join(CACHE_DIR, f"{query_hash}.json")

def search_memory(query_hash):
    path = _cache_path(query_hash)
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    return None

def store_memory(query_hash, output):
    path = _cache_path(query_hash)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=2)




# All your old memory/vector store functions go here

# def create_query_hash(ui_text: str, requirement_id: str) -> str:
#     import hashlib
#     combined = f"{requirement_id}:{ui_text}"
#     return hashlib.sha256(combined.encode("utf-8")).hexdigest()

# def search_memory(query_hash: str):
#     # implement memory search logic here
#     return None  # or actual cached object

# def store_memory(query_hash: str, result: dict):
#     # implement memory storage logic here
#     print(f"[INFO] Storing in memory: {query_hash}")
