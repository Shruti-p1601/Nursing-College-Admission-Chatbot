import os
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv
import asyncio

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
CLIENT = AsyncIOMotorClient(MONGO_URI, serverSelectionTimeoutMS=2000)
DATABASE = CLIENT["nursing_college_db"]
chats_collection = DATABASE["chats"]

# Fallback in-memory storage if MongoDB is not available
in_memory_chats = []

# Flag to avoid repeated connection timeouts
db_available = True

async def save_chat_message(session_id: str, role: str, content: str):
    global db_available
    if db_available:
        try:
            # Check connection before inserting
            await CLIENT.admin.command('ping')
            await chats_collection.insert_one({
                "session_id": session_id,
                "role": role,
                "content": content
            })
            return
        except Exception:
            db_available = False
            
    # Fallback
    in_memory_chats.append({
        "session_id": session_id,
        "role": role,
        "content": content
    })

async def get_chat_history(session_id: str, limit: int = 20):
    global db_available
    if db_available:
        try:
            await CLIENT.admin.command('ping')
            cursor = chats_collection.find({"session_id": session_id}).sort("_id", 1).limit(limit)
            history = await cursor.to_list(length=limit)
            return history
        except Exception:
            db_available = False
            
    # Fallback
    history = [msg for msg in in_memory_chats if msg["session_id"] == session_id]
    return history[-limit:]

