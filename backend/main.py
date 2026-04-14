from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uuid

# Relative imports from the backend package
from database import save_chat_message, get_chat_history
from chatbot import generate_response

app = FastAPI(title="Nursing College Admission Assistant API")

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, restrict this to the frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    session_id: str
    message: str

class ChatResponse(BaseModel):
    session_id: str
    response: str

@app.get("/")
def read_root():
    return {"message": "Welcome to Nursing College Admission Assistant API"}

@app.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    session_id = request.session_id
    user_message = request.message
    
    if not session_id:
        session_id = str(uuid.uuid4())
        
    try:
        # Save user message to memory
        await save_chat_message(session_id, "user", user_message)

        # Retrieve chat history
        history = await get_chat_history(session_id)
        
        # Format history for OpenAI
        formatted_history = [{"role": msg["role"], "content": msg["content"]} for msg in history]
        
        # Generate response using Chatbot API
        bot_response = await generate_response(formatted_history)

        # Save bot response to memory
        await save_chat_message(session_id, "assistant", bot_response)

        return ChatResponse(session_id=session_id, response=bot_response)

    except Exception as e:
        print(f"Error handling chat request: {e}")
        raise HTTPException(status_code=500, detail="Internal Server Error")

@app.post("/restart")
async def restart_chat(session_id: str):
    # Could clear the DB, but generating a new session ID on the frontend is cleaner.
    return {"message": "Use a new session_id to restart."}
