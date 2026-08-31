"""
Whirlwinde client — the one dependency an instrumented application takes on.

A single call, `whirlwinde.emit(binding_id, payload)`, hands the payload to
Conductor Lite. The application does not know what the Binding does; the logic
lives outside the codebase and can change without touching this app.

Standard library only, so the sample app runs with no pip install.
"""

import json
import os
import urllib.error
import urllib.request
from dataclasses import asdict, is_dataclass
from typing import Optional

CONDUCTOR_URL = os.environ.get("CONDUCTOR_URL", "http://localhost:4000")
TIMEOUT_SECONDS = 5


def _to_dict(payload):
    """Accept a dataclass, an object with __dict__, or a plain dict."""
    if is_dataclass(payload) and not isinstance(payload, type):
        return asdict(payload)
    if isinstance(payload, dict):
        return dict(payload)
    return dict(vars(payload))


def emit(binding_id: str, payload) -> Optional[dict]:
    """
    Send the payload to Conductor Lite for the given Binding.

    Returns the Conductor result, or None if the Conductor could not be reached.
    Never raises: instrumentation must not take the host application down.
    """
    body = json.dumps({"bindingId": binding_id, "payload": _to_dict(payload)}).encode()
    req = urllib.request.Request(
        f"{CONDUCTOR_URL}/execute",
        data=body,
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT_SECONDS) as res:
            result = json.loads(res.read())
    except urllib.error.HTTPError as e:
        detail = json.loads(e.read() or b"{}")
        print(f"    [whirlwinde] Conductor returned {e.code}: {detail.get('error', 'unknown error')}")
        if detail.get("hint"):
            print(f"    [whirlwinde] {detail['hint']}")
        return None
    except urllib.error.URLError as e:
        print(f"    [whirlwinde] could not reach Conductor at {CONDUCTOR_URL} ({e.reason})")
        print(f"    [whirlwinde] order was still persisted — the app keeps working")
        return None

    _print_result(result)
    return result


def _print_result(result: dict) -> None:
    for step in result.get("steps", []):
        print(f"    [conductor] {step}")

    label = "transformed payload" if result.get("matched") else "payload (unchanged)"
    print(f"    [conductor] {label}:")
    for line in json.dumps(result.get("output", {}), indent=2).splitlines():
        print(f"      {line}")
