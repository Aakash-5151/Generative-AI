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

app = FastAPI()

class eurondata(BaseModel):
    name: str
    age: int
    city: str
    course: str


@app.post("/euron/insert")
async def euron_data_insert_helper(data: eurondata):
    result = await euron_data.insert_one(data.dict())
    return {"message": "Data inserted data"}, str(result.inserted_id)


def euron_helper(doc):
    doc["id"] = str(doc["_id"])
    del doc["_id"]
    return doc


@app.get("/euron/get_data")
async def ger_euron_data():
    items = []
    cursor = euron_data.find({})
    async for doc in cursor:
        items.append(euron_helper(doc))
    return items
    
    