from collections import defaultdict
from time import time
from fastapi import Request, HTTPException

# max requests per window per API key
RATE_LIMIT   = 30
WINDOW_SEC   = 60

_request_log: dict = defaultdict(list)


async def rate_limit_middleware(request: Request, call_next):
    api_key = request.headers.get("X-API-Key", "anonymous")
    now     = time()

    _request_log[api_key] = [t for t in _request_log[api_key] if now - t < WINDOW_SEC]

    if len(_request_log[api_key]) >= RATE_LIMIT:
        raise HTTPException(status_code=429, detail="Rate limit exceeded. Try again later.")

    _request_log[api_key].append(now)
    return await call_next(request)
