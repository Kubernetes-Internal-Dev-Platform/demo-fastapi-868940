"""Faults for testing releases, switched on by the FAULT setting. Off by default."""

import asyncio
import itertools
import os
import time

FAULT = os.environ.get("FAULT", "")
_count = itertools.count()
_started = time.monotonic()
LATE = 300  # seconds, long enough for a release to pass all its checks

if FAULT == "crash":
    raise SystemExit("FAULT=crash: stopping at start")


async def strike(path: str) -> int | None:
    """Delay a request, or return the status it must fail with."""
    late = time.monotonic() - _started > LATE
    if path == "/readyz":
        return 503 if FAULT == "unready" or (FAULT == "late-down" and late) else None
    if not path.startswith("/hello"):
        return None
    if FAULT == "late-errors" and late:
        return 500
    if FAULT == "slow":
        await asyncio.sleep(2)
    if FAULT == "errors" and next(_count) % 5 == 0:
        return 500
    return 404 if FAULT == "business" else None
