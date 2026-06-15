from fastapi import FastAPI
from app.api.v1.endpoints import jobs, auth
from app.core.logging import setup_logging

app = FastAPI()

setup_logging()

app.include_router(jobs.router, prefix="/jobs", tags=["jobs"])
app.include_router(auth.router, prefix="/auth", tags=["auth"])

@app.get("/")
def read_root():
    return {"message": "Welcome to the Job Search Automation API"}