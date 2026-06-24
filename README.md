# FastAPI-Redis

# Env
source .venv/bin/activate

# Libraries
pip install redis fastapi "uvicorn[standard]" httpx
pip install jinja2

# Start uvicorn
uvicorn main:app --reload

