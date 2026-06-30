from fastapi import FastAPI
from contextlib import asynccontextmanager

from core.db import create_db_and_tables


@asynccontextmanager
async def lifespan(app:FastAPI):
    print("CONNECTING TO DB....")
    create_db_and_tables()
    yield
    print("SHUTTING DOWN....")


app = FastAPI(lifespan=lifespan)


@app.get("/")
async def home():
    return {"message":"this is home page"}