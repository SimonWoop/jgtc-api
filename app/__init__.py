from fastapi import FastAPI
from .database import database, engine, metadata

metadata.create_all(engine)

app = FastAPI(title="JGTC Bajnokság API")

@app.on_event("startup")
async def startup():
    await database.connect()

@app.on_event("shutdown")
async def shutdown():
    await database.disconnect()