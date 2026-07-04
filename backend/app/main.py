from fastapi import FastAPI
from .database import engine, Base
from . import models
Base.metadata.create_all(bind=engine)
app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello, FastAPI!"}

@app.post("/farmers")
def create_farmer():
    return {"message": "framer added successfully"}
