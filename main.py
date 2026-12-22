from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello Khaled"}

@app.get("/add/{a}/{b}")
def add(a: int, b: int):
    return {"result": a + b}


import os
from fastapi import Header, HTTPException

@app.get("/secret")
def secret(x_token: str = Header(default="")):
    token = os.getenv("API_TOKEN")
    if not token or x_token != token:
        raise HTTPException(status_code=401)
    return {"secret": "Accès autorisé"}
