from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

#GET,POST,PUT,PATCH

class User(BaseModel):
    name:str
    age:int
    email:str
@app.post("/users")
def create_user(user:User):
    return {"message":"User created","user":user}

@app.get("/")
def health():
    return {"message":"Good"}

@app.get("/contact")
def contact():
    return {"message":"FastAPI"}
