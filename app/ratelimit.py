import time
from collections import defaultdict
from fastapi import HTTPException, Request

hits: dict[str, list[float]] = defaultdict(list)

def limit(request: Request, max_hits: int = 60, window: int = 60):
    ip = request.client.host if request.client else 'unknown'
    now = time.time()
    hits[ip] = [t for t in hits[ip] if now - t < window]
    if len(hits[ip]) >= max_hits:
        raise HTTPException(429, 'slow down')
    hits[ip].append(now)
