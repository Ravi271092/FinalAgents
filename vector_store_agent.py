# agents/memory_agent.py
# from memory.vector_store_agent import create_query_hash, search_memory, store_memory

# class MemoryAgent:
#     def check_cache(self, ui_text, requirement_id):
#         query_hash = create_query_hash(ui_text, requirement_id)
#         cached = search_memory(query_hash)
#         return cached, query_hash

#     def store(self, query_hash, result):
#         store_memory(query_hash, result)

from memory.vector_store import create_query_hash, search_memory, store_memory

# class MemoryAgent:
#     def check_cache(self, ui_text: str, requirement_id: str):
#         query_hash = create_query_hash(ui_text, requirement_id)
#         cached = search_memory(query_hash)
#         return cached, query_hash

#     def store(self, query_hash: str, result: dict):
#         store_memory(query_hash, result)

class MemoryAgent:
    def check_cache(self, ui_text, requirement_id):
        query_hash = create_query_hash(ui_text, requirement_id)
        cached = search_memory(query_hash)
        if cached:
            print(f"[MemoryAgent] Cache hit for {requirement_id}")
        else:
            print(f"[MemoryAgent] Cache miss for {requirement_id}")
        return cached, query_hash

    def store(self, query_hash, result):
        print(f"[MemoryAgent] Storing result in memory with hash {query_hash}")
        store_memory(query_hash, result)


