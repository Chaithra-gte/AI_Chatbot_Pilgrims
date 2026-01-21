from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import json
from chatbot_logic import get_chatbot_response

app = FastAPI()

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load context from JSON
import os

# Load context from JSON
try:
    json_path = os.path.join(os.path.dirname(__file__), "context_data.json")
    with open(json_path, "r") as f:
        CONTEXT_DATA = json.load(f)
except Exception as e:
    print(f"Error loading context: {e}")
    CONTEXT_DATA = {}

class ChatRequest(BaseModel):
    message: str

@app.get("/")
async def root():
    return {"status": "ok", "message": "Temple AI Assistant API is running!", "endpoints": ["/chat"]}

@app.post("/chat")
async def chat(request: ChatRequest):
    context_str = json.dumps(CONTEXT_DATA, indent=2)
    response = get_chatbot_response(request.message, context_str)
    return {"reply": response}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
