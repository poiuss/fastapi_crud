from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class ItemCreate(BaseModel):
    name: str
    price: int

class Item(ItemCreate):
    id: int

db = []
next_id = 1

@app.post("/items", response_model=Item)
def create_item(data: ItemCreate):
    global next_id
    item = Item(id=next_id, **data.model_dump())
    next_id += 1
    db.append(item)
    return item

@app.get("/items", response_model=list[Item])
def read_items():
    return db

@app.get("/items/{item_id}", response_model=Item)
def read_item(item_id: int):
    for item in db:
        if item.id == item_id:
            return item
    raise HTTPException(status_code=404, detail="Item not found")

@app.put("/items/{item_id}", response_model=Item)
def update_item(item_id: int, data: ItemCreate):
    for i, item in enumerate(db):
        if item.id == item_id:
            updated = Item(id=item_id, **data.model_dump())
            db[i] = updated
            return updated
    raise HTTPException(status_code=404, detail="Item not found")

@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    for i, item in enumerate(db):
        if item.id == item_id:
            db.pop(i)
            return {"ok": True}
    raise HTTPException(status_code=404, detail="Item not found")

