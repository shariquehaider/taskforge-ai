from datetime import datetime, timezone
from uuid import uuid4
from app.db.database import get_database

COLLECTION_NAME = "conversations"

def get_date() -> datetime:
    return datetime.now(timezone.utc)

async def create_conversation(user_id: str, message: str) -> str:
    try:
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

        database = get_database()
        await database[COLLECTION_NAME].insert_one(document)
    
        return conversation_id
    except Exception as e:
        print(f"Error creating conversation: {e}")
        raise e

async def get_conversation(conversation_id: str, user_id: str) -> dict | None:
    database = get_database()
    document = await database[COLLECTION_NAME].find_one({"conversation_id": conversation_id, "user_id": user_id})
    return document


async def add_message(conversation_id: str, user_id: str, message: str) -> None:
    now = get_date()

    message_document = {
        "role": "user",
        "content": message,
        "created_at": now,
    }

    database = get_database()

    try:
        result = await database[COLLECTION_NAME].update_one(
            {
                "conversation_id": conversation_id,
                "user_id": user_id,
            },
            {
                "$push": {"messages": message_document},
                "$set": {"updated_at": now},
            },
        )
        return result.modified_count == 1
    except Exception as e:
        print(f"Error adding message to conversation: {e}")
        raise e
