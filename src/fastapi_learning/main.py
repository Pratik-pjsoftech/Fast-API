from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

posts: list[dict] = [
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

@app.get("/api/posts")

def get_posts():
    return posts
