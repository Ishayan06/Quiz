import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")

if not MONGO_URI:
    raise ValueError("❌ MONGO_URI not found in .env file")

try:
    client = MongoClient(MONGO_URI)
    
    # Force connection check
    client.admin.command("ping")
    
    print("✅ MongoDB Connected Successfully")

    db = client["quizApp"]

except Exception as e:
    print("❌ MongoDB Connection Failed:", e)

def get_users_collection():
    return db["users"]