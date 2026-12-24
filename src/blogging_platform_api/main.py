from fastapi import FastAPI
from .db import BlogDatabase as blog
from .models import Post

app = FastAPI()

# test = Post(title="title1", content="content1", category="category1", tags=["item1", "item2"])

@app.get("/")
async def root():
    return "ok"

@app.post("/posts")
async def create_post(post: Post):
    return blog.create_post(post)

@app.patch("/posts/{id}")
async def update_post(id: int, post: Post):
    return blog.update_post(id, post)

@app.delete("/posts/{id}")
async def delete_post(id: int):
    return blog.delete_post(id)

@app.get("/posts/{id}")
async def get_post(id: str):
    return blog.get_post(id)

@app.get("/posts")
async def list_posts(term: str | None = None):
    return blog.get_posts(term)