import asyncio
from app.config.db import db

async def test_connection():
    collections = await db.list_collection_names()
    print("Connected to MongoDB! Collections:", collections)

asyncio.run(test_connection())
