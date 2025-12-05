# app/config/db.py
from motor.motor_asyncio import AsyncIOMotorClient
from app.config.constants import MONGO_URI, DATABASE_NAME

client = AsyncIOMotorClient(MONGO_URI)
db = client[DATABASE_NAME]

def get_collection(name: str):
    return db[name]

print(f"Connected to MongoDB database: {DATABASE_NAME}")
