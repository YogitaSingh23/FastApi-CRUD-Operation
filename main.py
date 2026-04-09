from fastapi import FastAPI, HTTPException, Body ,Depends
from pydantic import BaseModel, Field
from typing import List
from typing import Optional
import uvicorn

app = FastAPI()

class Item(BaseModel):
    id : int
    name : str = Field(None, title="name of the student", max_length=10)
    subjects : List[str] = []


class Student(BaseModel):
    id : int
    name : str = Field(None, title="name of the student", max_length=10)
    subjects : List[str] = []

items_db = {}

@app.get("/items/{item_id}")
def read_item(item_id: int):
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    return items_db[item_id]

@app.post("/items/")
def create_item(item: Item):
    item_id = len(items_db)+1
    items_db[item_id] = item
    return {"message": "Item created", "item_id": item_id, "item": item}

@app.put("/items/{item_id}")
def update_item(item_id: int, item: Item):
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    items_db[item_id] = item
    return {"message": "Item updated", "item_id": item_id,  "item": item}

@app.delete("/items/{item_id}")
def delete_item(item_id: int): 
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    del items_db[item_id]
    return {"message": "Item"}