from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()

@app.get("/")
def home():
    return {"message":"my fist api is working"}

@app.get("/about")
def about(name,age:int):
    return {
        "your name": name,
        "and age": age,
        "wellcome to": "this is about page"
    }
