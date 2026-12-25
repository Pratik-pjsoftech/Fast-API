from fastapi import FastAPI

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
        "id": 2,  # <-- Added missing comma here
        "author": "Sanjay Ghatage",
        "title": "Reactapi is awesome.",
        "content": "This framework is really easy to use and super fast",
        "date_posted": "october 25,2026",
    },
]

@app.get("/")
def home():
    return {"message": "Hello developer"}

@app.get("/api/posts")

def get_posts():
    return posts  # <-- Removed curly braces { }
