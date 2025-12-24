from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class User(BaseModel):
    name: str
    email: str

users_db = {}
user_id_counter = 1

@app.post("/users", status_code=201)
def create_user(user: User):
    global user_id_counter
    user_id = user_id_counter
    users_db[user_id] = user.model_dump()
    user_id_counter += 1
    return {"id": user_id, **user.model_dump()}

@app.get("/users/{user_id}")
def get_user(user_id: int):
    if user_id in users_db:
        return users_db[user_id]
    return {"error": "User not found"}, 404