import json
import urllib.error
import urllib.parse
import urllib.request
from typing import Any

BASE = "https://polycoolapp.com/api/v1"
UA = "polycool-dify-plugin/0.1.0"


def get(path: str, **params: Any) -> dict:
    """GET a Polycool API route and return the JSON answer. Raises ValueError with a short message on error."""
    query = {k: v for k, v in params.items() if v not in (None, "")}
    url = BASE + path + ("?" + urllib.parse.urlencode(query) if query else "")
    req = urllib.request.Request(url, headers={"Accept": "application/json", "User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=30) as res:
            return json.loads(res.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        try:
            body = json.loads(e.read().decode("utf-8", "replace"))
            msg = body.get("message") or body.get("error") or f"HTTP {e.code}"
        except ValueError:
            msg = f"HTTP {e.code}"
        raise ValueError(f"Polycool API error: {msg}") from None
    except (urllib.error.URLError, TimeoutError) as e:
        raise ValueError(f"Polycool API unreachable: {e}") from None
