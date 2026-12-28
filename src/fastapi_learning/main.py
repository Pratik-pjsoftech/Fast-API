from enum import IntEnum
from typing import Optional, List

from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import HTMLResponse, PlainTextResponse
from pydantic import BaseModel, Field
import json

app = FastAPI()

class PriorityLevel(IntEnum):
    low = 1
    medium = 2
    high = 3

class PostBase(BaseModel):
    author: str = Field(..., min_length=1, max_length=50, description="Author of the post")
    title: str = Field(..., min_length=1, max_length=100, description="Title of the post")
    content: str = Field(..., min_length=1, description="Content of the post")
    priority: PriorityLevel = Field(default=PriorityLevel.low, description="Priority level of the post")

class PostCreate(PostBase):
    pass

class Post(PostBase):
    post_id: int = Field(..., description="Unique identifier for the post") 

class PostUpdate(BaseModel):
    author:Optional[str] = Field(None, min_length=1, max_length=50, description="Author of the post")
    title: Optional[str] = Field(None, min_length=1, max_length=100, description="Title of the post")
    content:Optional[str] = Field(None, min_length=1, description="Content of the post")
    priority:Optional[PriorityLevel] = Field(None, description="Priority level of the post")



posts = [
    Post(
        post_id=1,
        author="Pratik Ghatage",
        title="Fast api is awesome.",
        content="This framework is really easy to use and super fast",
        priority= PriorityLevel.high
    ),
    Post(
        post_id=2,
        author="Sanjay Ghatage",
        title="Reactapi is awesome.",
        content="This framework is really easy to use and super fast",
        priority= PriorityLevel.medium
    )
]

@app.get("/", response_class=HTMLResponse, description="Home page displaying the first post")
def home():
    return f"<h1>{posts[0].title}</h1><p>{posts[0].content}</p>"

@app.get("/posts", response_class=PlainTextResponse)
def get_posts(first_n: int | None = None):
    selected_posts = posts[:first_n] if first_n is not None else posts
    lines = [post.model_dump_json() for post in selected_posts]
    return "\n".join(lines)


@app.get("/posts/{post_id}", response_model=Post)
def get_post(post_id: int):
    for post in posts:
        if post.post_id  == post_id:
            return post
    raise HTTPException(status_code=404, detail="Post not found")   

@app.post("/posts", response_model=Post, status_code=201)
def create_post(post: PostCreate):
    new_id = max((p.post_id for p in posts), default=0) + 1
    new_post = Post(**post.model_dump(), post_id=new_id)
    posts.append(new_post)
    return new_post



@app.put("/posts/{post_id}", response_model=Post)
def update_post(post_id: int, updated_post: PostUpdate):
    for post in posts:
        if post.post_id == post_id:
            for field, value in updated_post.dict(exclude_unset=True).items():
                setattr(post, field, value)
            return post
    raise HTTPException(status_code=404, detail="Post not found")

@app.delete("/posts/{post_id}", response_model=Post)
def delete_post(post_id: int):
    for post in posts:
        if post.post_id == post_id:
            posts.remove(post)
            return {"result": "Post deleted"}
    raise HTTPException(status_code=404, detail="Post not found")