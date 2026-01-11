from fastapi import FastAPI, HTTPException
from app.schemas import PostCreate
app = FastAPI()

text_posts = {
    1: {"title": "New Post", "content": "Cool test post"},
    2: {"title": "Morning Thoughts", "content": "Woke up feeling productive today"},
    3: {"title": "Tech Update", "content": "Exploring new features in Python"},
    4: {"title": "Workout Log", "content": "Completed a full-body workout"},
    5: {"title": "Food Diary", "content": "Tried a healthy homemade meal"},
    6: {"title": "Learning Note", "content": "Practiced data structures today"},
    7: {"title": "Weekend Plan", "content": "Planning a short trip with family"},
    8: {"title": "Project Update", "content": "Made progress on the backend API"},
    9: {"title": "Motivation", "content": "Consistency beats motivation"},
    10: {"title": "Reflection", "content": "Grateful for small wins today"}
}
@app.get("/posts")
def get_all_posts(limit: int = None):
    if limit:
        return list(text_posts.values()) [:limit]
    return text_posts


@app.get("/post/{id}")
def get_post(id:int):
    if id not in text_posts:
        raise HTTPException(404, "Post not found")
    return text_posts.get(id)

@app.post("/post")
def create_post(post: PostCreate):
    new_post = {"title": post.title, "content":post.content}
    text_posts[max(text_posts.keys())+1] = new_post
    return new_post