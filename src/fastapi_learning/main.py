from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.responses import PlainTextResponse 
import json

app = FastAPI()

posts = [
    {
        "id": 1,
        "author": "Pratik Ghatage",
        "title": "Fast api is awesome.",
        "content": "This framework is really easy to use and super fast",
        "date_posted": "october 26,2026",
    },
    {
        "id": 2,  
        "author": "Sanjay Ghatage",
        "title": "Reactapi is awesome.",
        "content": "This framework is really easy to use and super fast",
        "date_posted": "october 25,2026",
    },
]

@app.get("/", response_class=HTMLResponse)
def home():
    return f"<h1>{posts[0]['title']}</h1><p>{posts[0]['content']}</p>"

@app.get("/posts", response_class=PlainTextResponse)
def get_posts():
    lines=[json.dumps(post) for post in posts]
    return "\n".join(lines)

@app.get("/posts/{post_id}")
def get_post(post_id: int):
    for post in posts:
        if post["id"] == post_id:
            return {"result": post}
    return {"error": "Post not found"}
