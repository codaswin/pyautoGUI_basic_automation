import fastapi
from fastapi import FastAPI
import uvicorn

app = FastAPI()

@app.get("/")
def read_root():
    return {"Hello": "World"}  

@app.get("/items/{item_id}")
def read_item(item_id: int, q: str = None):
    return {"item_id": item_id, "q": q} 

@app.post("/items/")
def create_item(item: dict):
    return {"item_name": item["name"], "item_price": item["price"]} 
