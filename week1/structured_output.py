## Import Libraries
import json
import urllib.error
import urllib.request
from pathlib import Path

from pydantic import BaseModel, Field


class Order(BaseModel):
    product_name: str = Field(description="The Name of the product")
    price: float = Field(description="The price  of the product")
    amount: int = Field(description="The amount of the product")


schema = Order.model_json_schema()

API_KEY = ""
env_path = Path(__file__).with_name(".env")
with env_path.open("r", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if line.startswith("GEMINI_API_KEY="):
            API_KEY = line.split("=", 1)[1].strip().strip("\"'")
            break

prompt = """Extract the order details from the following customer message.

Product: the exact name of the purchased item.
Price: the price of one unit.
Amount: the number of units.

Customer message:
"I want 3 coffees, and the price of each coffee is 75 Egyptian pounds."""

def call_llm(prompt):
    url = "https://generativelanguage.googleapis.com/v1beta/interactions"
    headers = {
        "x-goog-api-key": API_KEY,
        "Content-Type": "application/json",
        "Api-Revision": "2026-05-20",
    }
    body = {
        "model": "gemini-3.8-flash",
        "input": prompt,
        "response_format": {
            "type": "text",
            "mime_type": "application/json",
            "schema": schema,
        },
    }
    data = json.dumps(body).encode("utf-8")
    request = urllib.request.Request(url, data=data, headers=headers)
    with urllib.request.urlopen(request) as response:
        raw = response.read()
        result = json.loads(raw)
        return result

try:
    reply = call_llm(prompt)
    print(reply)
    for step in reply["steps"]:
        if step["type"] == "model_output":
            text = step["content"][0]["text"]
    order = Order.model_validate_json(text)
    print(order)
except urllib.error.HTTPError as e:
    print("CODE:", e.code)
    print(e.read().decode("utf-8"))