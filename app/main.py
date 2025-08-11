from fastapi import FastAPI
from app.routes import auth,doctors,appointments,prescriptions
from app.database import *
import asyncio

app = FastAPI()

@app.on_event("startup")
async def on_startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

app.include_router(auth.router)
app.include_router(doctors.router)
app.include_router(appointments.router)
app.include_router(prescriptions.router)

