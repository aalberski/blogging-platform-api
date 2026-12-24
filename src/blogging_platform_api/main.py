from fastapi import FastAPI
from .db import BlogDatabase as blog

app = FastAPI()

@app.get("/")
async def root():
    return "ok"

@app.post("/posts")
async def create_post():
    return blog.create_post()

@app.patch("/posts")
async def update_post():
    return None

@app.delete("/posts/{id}")
async def delete_post(id: str):
    return None

@app.get("/posts/{id}")
async def get_post(id: str):
    return None

@app.get("/posts")
async def list_posts(term: str | None = None):
    return blog.create_post()