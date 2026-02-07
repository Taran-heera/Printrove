import requests

class HTTPError(RuntimeError):
    pass

def request_json(method: str, url: str, headers=None, params=None, json=None, timeout=30):
    resp = requests.request(method, url, headers=headers, params=params, json=json, timeout=timeout)
    if not resp.ok:
        raise HTTPError(f"{method} {url} failed: {resp.status_code} {resp.text}")
    return resp.json()

def request_bytes(method: str, url: str, headers=None, params=None, timeout=30):
    resp = requests.request(method, url, headers=headers, params=params, timeout=timeout)
    if not resp.ok:
        raise HTTPError(f"{method} {url} failed: {resp.status_code} {resp.text}")
    return resp.content
