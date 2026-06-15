from typing import List, Optional
from sqlalchemy.orm import Session
from app.db.models import Job
from app.schemas.job import JobSearchSchema

def search_jobs(db: Session, search_criteria: JobSearchSchema) -> List[Job]:
    query = db.query(Job)

    if search_criteria.title:
        query = query.filter(Job.title.ilike(f"%{search_criteria.title}%"))
    
    if search_criteria.location:
        query = query.filter(Job.location.ilike(f"%{search_criteria.location}%"))
    
    if search_criteria.company:
        query = query.filter(Job.company.ilike(f"%{search_criteria.company}%"))

    return query.all()

def get_job_by_id(db: Session, job_id: int) -> Optional[Job]:
    return db.query(Job).filter(Job.id == job_id).first()