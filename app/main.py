from fastapi import FastAPI

from . import store
from .models import Wiki

# build variant 2
app = FastAPI(title="Wiki service", version="0.1.2")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/wikis")
def search(name: str = ""):
    return store.find_by_name(name)


@app.post("/wikis")
def create(item: Wiki):
    store.add(item.name)
    return item
