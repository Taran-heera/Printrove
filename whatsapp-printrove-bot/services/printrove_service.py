import time
import requests
from typing import Any, Dict, Optional

from utils.config import (
    PRINTROVE_TOKEN, PRINTROVE_EMAIL, PRINTROVE_PASSWORD,
)
from utils.http import request_json

BASE = "https://api.printrove.com/api/external"

_cached_token: Optional[str] = None
_cached_token_expiry: int = 0

def _get_token() -> str:
    """
    Prefer PRINTROVE_TOKEN if provided, else generate from email/password.
    Printrove auth/token endpoint documented here.
    """
    global _cached_token, _cached_token_expiry

    if PRINTROVE_TOKEN:
        return PRINTROVE_TOKEN

    now = int(time.time())
    if _cached_token and now < _cached_token_expiry:
        return _cached_token

    if not PRINTROVE_EMAIL or not PRINTROVE_PASSWORD:
        raise RuntimeError("Provide PRINTROVE_TOKEN or PRINTROVE_EMAIL + PRINTROVE_PASSWORD")

    url = f"{BASE}/token"
    headers = {"Content-Type": "application/json", "Accept": "application/json"}
    payload = {"email": PRINTROVE_EMAIL, "password": PRINTROVE_PASSWORD}
    data = request_json("POST", url, headers=headers, json=payload)

    _cached_token = data["access_token"]
    # expires_at exists; simplest: refresh every hour
    _cached_token_expiry = now + 3600
    return _cached_token

def _auth_headers() -> Dict[str, str]:
    return {
        "Authorization": f"Bearer {_get_token()}",
        "Content-Type": "application/json",
        "Accept": "application/json",
    }

def add_design_by_url(image_url: str, name: str) -> Dict[str, Any]:
    """
    POST /designs/url expects URL + name.
    """
    url = f"{BASE}/designs/url"
    payload = {"url": image_url, "name": name}
    return request_json("POST", url, headers=_auth_headers(), json=payload)

def create_order(payload: Dict[str, Any]) -> Dict[str, Any]:
    """
    POST /orders Create Order.
    """
    url = f"{BASE}/orders"
    return request_json("POST", url, headers=_auth_headers(), json=payload)

def get_order(order_id: int) -> Dict[str, Any]:
    url = f"{BASE}/orders/{order_id}"
    return request_json("GET", url, headers=_auth_headers())
