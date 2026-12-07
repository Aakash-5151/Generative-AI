from fastapi import FastAPI
from pydantic import BaseModel
from motor.motor_asyncio import AsyncIOMotorClient
from bson import ObjectId
import os

from dotenv import load_dotenv

load_dotenv()

mongo_uri = os.getenv("MONGO_URI")

client =AsyncIOMotorClient(mongo_uri)
db = client["EuronDB"]
euron_data = db["Table1"]