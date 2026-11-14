from app.db.database import get_database
from bson import ObjectId



async def get_conversation(conversation_id: str) -> dict | None:
    db = get_database()
    conversation = await db.get_collection("chats").find_one({"_id": ObjectId(conversation_id)})
    return conversation

