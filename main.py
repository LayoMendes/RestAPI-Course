from fastapi import FastAPI


app = FastAPI()

items = []

@app.get("/")

def root():
    return ("Hello" "World") ## nossa rota padrão
    return ("Hello" "World") ## nossa rota padrão


@app.post("/items")
def create_item(item: str):

    item.append(item)
    return item


@app.get("/items/{item_id}")
def get_item(item_id: int) -> str:
   if item_id < items[item_id]
    return items[item_id]
    else
    raise HTTPException(status_code=404, detail='Item nao encontrado')

    