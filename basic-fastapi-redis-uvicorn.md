from fastapi import FastAPI
from redis import Redis
import httpx
import json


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


@app.get('/posts')
async def read_item():

    # Get values from Redis
    value = app.state.redis.get('posts')

    # If is empty get new values from endpoint (external API)
    if value is None:
        
        response = await app.state.http_client.get("https://jsonplaceholder.typicode.com/posts")      
        
        print(f"Response: {response.status_code}")  
        value = response.json()
        print(f"Type: {type(value)}")
        
        data_str = json.dumps(value)
        
        app.state.redis.set(
            "posts",
            data_str
        )
    
        return value
    
    return json.loads(value)

