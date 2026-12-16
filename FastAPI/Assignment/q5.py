
import requests
from fastapi import FastAPI
from openai import OpenAI
from dotenv import load_dotenv
from pydantic import BaseModel
import os
load_dotenv()

app = FastAPI()


EURON_API_KEY = os.getenv("EURON_API_KEY")
client = OpenAI(api_key=EURON_API_KEY, base_url="https://api.euron.one/api/v1/euri")

class generate_url(BaseModel):
    query: str

@app.post("/generateimage")
def generate_image(query: generate_url):
    responce = client.images.generate(
        model="black-forest-labs/FLUX-1-schnell",
        prompt= query.query,
        n=1
    )
    return {"message": responce.data[0].url}

# print()

@app.post("/generatetext")
def generate_text(query: generate_url):
    url = "https://api.euron.one/api/v1/euri/chat/completions"
    headers = {
        "Authorization": f"Bearer {EURON_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "gemini-3.8-flash",
        "messages": [
            {
                "role": "user",
                "content": query.query
            }
        ],
        "temperature": 0.7,
        "max_tokens": 1000
    }

    responce = requests.post(url, headers=headers, json=payload)

    data = responce.json()
    # print(data["choices"][0]["message"]["content"])
    return data["choices"][0]["message"]["content"]