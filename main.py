from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello Khaled"}

@app.get("/add/{a}/{b}")
def add(a: int, b: int):
    return {"result": a + b}
