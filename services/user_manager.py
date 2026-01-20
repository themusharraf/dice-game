from utils.file_handler import read_json, write_json
from config import DATA_FILE
from datetime import datetime

def now_str():
    return datetime.utcnow().strftime("%Y-%m-%d/%H:%M:%S")

async def register_user(tg_id: int, fullname: str, username: str):
    users = await read_json(DATA_FILE)
    if str(tg_id) not in users:
        users[str(tg_id)] = {
            "fullname": fullname,
            "username": username,
            "registered_at": now_str(),
            "stats": {"total_games": 0, "wins": 0, "losses": 0, "score": 0},
            "hourly": {"score": 0, "last_reset": now_str()},
            "weekly": {"score": 0, "last_reset": now_str()}
        }
        await write_json(DATA_FILE, users)
    return users[str(tg_id)]


async def update_user_score(tg_id: int, score: int):
    users = await read_json(DATA_FILE)
    user = users[str(tg_id)]
    user["stats"]["score"] += score
    user["stats"]["total_games"] += 1
    await write_json(DATA_FILE, users)

