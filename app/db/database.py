from pymongo import AsyncMongoClient
import os
from dotenv import load_dotenv

load_dotenv()

URI = os.getenv("MONGO_URI")

db = None

async def connect_to_database() -> None:
    global db
    client = AsyncMongoClient(URI)
    db = client.get_database("taskforge-ai")
    print("Connected to MongoDB")

    return

def get_database() -> AsyncMongoClient:
    return db