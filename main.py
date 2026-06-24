import httpx
import json

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from redis import Redis



app = FastAPI()

@app.on_event("startup")
async def startup_event():
    app.state.redis = Redis(
        host='localhost',
        port=6379,
        decode_responses=True
    )
    app.state.http_client = httpx.AsyncClient()

@app.on_event("shutdown")
async def shutdown_event():
    app.state.redis.close()
    await app.state.http_client.aclose()


@app.get("/", response_class=HTMLResponse)
def home():
    return f"<h1>Test html</h1>"


