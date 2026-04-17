from fastapi import FastAPI
from app.database import Base, engine
from app.routers import auth, tasks

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Task Manager API",
    version="1.0.0",
    description="A JWT-based task management API built with FastAPI."
)

@app.get("/", tags=["Root"])
def root():
    return {"message": "Task Manager API is running"}

app.include_router(auth.router)
app.include_router(tasks.router)
