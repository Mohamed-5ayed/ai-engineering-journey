from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ValidationError

from structured_output import Order, call_llm

app = FastAPI()


class OrderRequest(BaseModel):
    text: str


@app.post("/order")
def create_order(order_request: OrderRequest):
    reply = call_llm(order_request.text)

    text = None
    for step in reply["steps"]:
        if step.get("type") == "model_output":
            text = step["content"][0]["text"]
            break

    if text is None:
        raise HTTPException(status_code=422, detail="No model output in the reply")

    try:
        order = Order.model_validate_json(text)
    except ValidationError:
        raise HTTPException(status_code=422, detail="The reply did not match the Order shape")

    return order