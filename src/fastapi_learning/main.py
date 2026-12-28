from enum import IntEnum
from typing import Optional, List

from fastapi import FastAPI
from fastapi.responses import HTMLResponse, PlainTextResponse
from pydantic import BaseModel, Field
import json

app = FastAPI()

posts = [
    {
        "id": 1,
        "author": "Pratik Ghatage",
        "title": "Fast api is awesome.",
        "content": "This framework is really easy to use and super fast",
        "date_posted": "october 26,2026"
    },
    {
        "id": 2,
        "author": "Sanjay Ghatage",
        "title": "Reactapi is awesome.",
        "content": "This framework is really easy to use and super fast",
        "date_posted": "october 25,2026"
    },
]

@app.get("/", response_class=HTMLResponse)
def home():
    return f"<h1>{posts[0]['title']}</h1><p>{posts[0]['content']}</p>"

@app.get("/posts", response_class=PlainTextResponse)
def get_posts(first_n: int | None = None):
    selected_posts = posts[:first_n] if first_n is not None else posts
    lines = [json.dumps(post) for post in selected_posts]
    return "\n".join(lines)

@app.get("/posts/{post_id}")
def get_post(post_id: int):
    for post in posts:
        if post["id"] == post_id:
            return {"result": post}
    return {"error": "Post not found"}

@app.post("/posts")
def create_post(post: dict):
    post["id"] = len(posts) + 1
    posts.append(post)
    return {"result": post}

@app.put("/posts/{post_id}")
def update_post(post_id: int, updated_post: dict):
    for post in posts:
        if post["id"] == post_id:
            post.update(updated_post)
            return {"result": post}
    return {"error": "Post not found"}

@app.delete("/posts/{post_id}")
def delete_post(post_id: int):
    for post in posts:
        if post["id"] == post_id:
            posts.remove(post)
            return {"result": "Post deleted"}
    return {"error": "Post not found"}