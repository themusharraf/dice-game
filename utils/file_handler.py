import json
import asyncio

lock = asyncio.Lock()

async def read_json(file_path):
    async with lock:
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                return json.load(f)
        except FileNotFoundError:
            return {}

async def write_json(file_path, data):
    async with lock:
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
