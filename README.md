# FastAPI-Redis

# Env
source .venv/bin/activate

# Libraries
pip install redis fastapi "uvicorn[standard]" httpx

# Start uvicorn
uvicorn main:app --reload

