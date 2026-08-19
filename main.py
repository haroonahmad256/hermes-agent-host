import os
from fastapi import FastAPI
from hermes import Hermes

app = FastAPI()

# Initialize your agent framework
agent = Hermes(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url=os.getenv("OPENAI_API_BASE")
)

@app.get("/")
def health_check():
    # This public URL endpoint allows external pings to keep the container awake
    return {"status": "Hermes running 24/7"}
