from fastapi import FastAPI
from . import models
from .database import engine
from .routes import router
models.Base.metadata.create_all(bind=engine)
app = FastAPI(
    title="Customer Support Ticket API",
    description="REST API for managing customer support tickets using FastAPI and PostgreSQL.",
    version="1.0.0"
)
app.include_router(router)
@app.get("/")
def root():
    return {"message": "Customer Support Ticket API is running. Go to /docs to test endpoints."}