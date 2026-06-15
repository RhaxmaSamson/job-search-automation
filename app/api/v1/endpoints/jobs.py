from fastapi import APIRouter, HTTPException
from typing import List
from app.schemas.job import JobCreate, JobUpdate, Job
from app.crud.job import create_job, get_job, update_job, delete_job, get_jobs

router = APIRouter()

@router.post("/", response_model=Job)
async def create_new_job(job: JobCreate):
    return await create_job(job)

@router.get("/{job_id}", response_model=Job)
async def read_job(job_id: int):
    job = await get_job(job_id)
    if job is None:
        raise HTTPException(status_code=404, detail="Job not found")
    return job

@router.put("/{job_id}", response_model=Job)
async def update_existing_job(job_id: int, job: JobUpdate):
    updated_job = await update_job(job_id, job)
    if updated_job is None:
        raise HTTPException(status_code=404, detail="Job not found")
    return updated_job

@router.delete("/{job_id}", response_model=dict)
async def delete_existing_job(job_id: int):
    result = await delete_job(job_id)
    if not result:
        raise HTTPException(status_code=404, detail="Job not found")
    return {"detail": "Job deleted successfully"}

@router.get("/", response_model=List[Job])
async def read_jobs(skip: int = 0, limit: int = 10):
    return await get_jobs(skip=skip, limit=limit)