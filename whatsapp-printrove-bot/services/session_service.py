from typing import Any, Dict, Tuple
from db.store import get_session, upsert_session, clear_session

STATE_IDLE = "IDLE"
STATE_WAITING_DETAILS = "WAITING_DETAILS"

def load_or_create(user_id: str) -> Tuple[str, Dict[str, Any]]:
    s = get_session(user_id)
    if not s:
        upsert_session(user_id, STATE_IDLE, {})
        return STATE_IDLE, {}
    return s["state"], s["data"]

def set_state(user_id: str, state: str, data: Dict[str, Any]):
    upsert_session(user_id, state, data)

def reset(user_id: str):
    clear_session(user_id)
