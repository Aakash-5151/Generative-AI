from fastapi import FastAPI # Fastapi is a modern, fast (high-performance), 
                            # web framework for building APIs with Python 3.6+ based on standard Python type hints.
                            
from pydantic import BaseModel # Pydantic is a data validation and settings management library for Python.
from motor.motor_asyncio import AsyncIOMotorClient  # pyright: ignore[reportMissingImports]
from bson import ObjectId  # pyright: ignore[reportMissingImports]
import os

from dotenv import load_dotenv

load_dotenv()

mongo_uri = os.getenv("MONGO_URI")

client =AsyncIOMotorClient(mongo_uri)
db = client["EuronDB"]
euron_data = db["Table1"]

app = FastAPI() # this is the insatance of the FastAPI class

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
    
@app.put("/euron/update/{name}")
async def update_euron_data(name:str, data: eurondata):
    result = await euron_data.update_one({"name": name}, {"$set": data.model_dump()})
    if result.matched_count == 0:
        return {"message": "Data not found"}
    return {"message": "Data updated successfully"}

@app.delete("/euron/delete/{id}")
async def delete_data(id: str, data: eurondata):
    result = await euron_data.delete_one({"_id":ObjectId(id)}, {"$set": data.dict()})
    if result.matched_count == 0:
        return {"message": "Data not found"}
    return {"message": "Data deleted successfully"}

