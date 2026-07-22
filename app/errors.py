from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

def install_errors(app: FastAPI):
    @app.exception_handler(404)
    async def not_found(_request: Request, _exc):
        return JSONResponse({'detail': 'not found'}, status_code=404)
