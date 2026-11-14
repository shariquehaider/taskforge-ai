from datetime import datetime, timezone
from uuid import uuid4
from app.db.database import get_collection

COLLECTION_NAME = "conversations"

def get_date() -> datetime:
    return datetime.now(timezone.utc)

async def create_conversation(user_id: str, message: str) -> str:
    conversation_id = str(uuid4())
    now = get_date()

    document = {
        "conversation_id": conversation_id,
        "user_id": user_id,
        "title": message[:50],
        "messages": [],
        "created_at": now,
        "updated_at": now,
    }

    await get_collection(COLLECTION_NAME).insert_one(document)
    return conversation_id

async def get_conversation(conversation_id: str) -> dict | None:
    document = await get_collection(COLLECTION_NAME).find_one({"conversation_id": conversation_id})
    return document


async def add_message(conversation_id: str, user_id: str, message: str) -> None:
    now = get_date()

    message_document = {
        "role": "user",
        "content": message,
        "created_at": now,
    }

    result = await get_collection(COLLECTION_NAME).update_one(
        {
            "conversation_id": conversation_id,
            "user_id": user_id,
        },
        {
            "$push": {
                "messages": message_document
            }
        },
        {
            "$set": { "updated_at": now }
        }
    )
    return result.modified_count == 1