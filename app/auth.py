import os
from fastapi import Header, HTTPException

def require_key(x_api_key: str | None = Header(default=None)):
    expected = os.getenv('BOOKMARK_API_KEY')
    if not expected:
        return
    if x_api_key != expected:
        raise HTTPException(401, 'invalid api key')
