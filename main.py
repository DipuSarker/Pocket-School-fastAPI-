from fastapi import FastAPI

app = FastAPI()

@app.get('/')
def read_root():
    return {"message": "Hello fastapi"}

@app.get('/item/{item_id}')
def read_item(item_id: int, q:str = None):
    return {"item_id": item_id, "query": q}