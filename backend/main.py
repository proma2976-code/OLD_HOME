from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from database import Base, engine
from routers import reception, kitchen

# Create all tables in MySQL automatically
Base.metadata.create_all(bind=engine)
from database import Base, engine
import models  # noqa: F401

Base.metadata.create_all(bind=engine)
app = FastAPI(title="Old Home API", version="1.0.0")

# Allow frontend (Vite) to call this backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173", "*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register feature routers
app.include_router(reception.router)
app.include_router(kitchen.router)


@app.get("/")
def root():
    return {"message": "Old Home FastAPI Backend is running!"}
