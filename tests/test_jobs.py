from fastapi.testclient import TestClient
from app.main import app
from app.db.session import get_db
from app.crud.job import create_job, get_job, update_job, delete_job
from app.schemas.job import JobCreate, JobUpdate

client = TestClient(app)

def test_create_job():
    job_data = {"title": "Software Engineer", "description": "Develop software solutions", "company": "Tech Corp"}
    response = client.post("/api/v1/jobs/", json=job_data)
    assert response.status_code == 201
    assert response.json()["title"] == job_data["title"]

def test_read_job():
    job_id = 1  # Assuming a job with ID 1 exists
    response = client.get(f"/api/v1/jobs/{job_id}")
    assert response.status_code == 200
    assert "title" in response.json()

def test_update_job():
    job_id = 1  # Assuming a job with ID 1 exists
    update_data = {"title": "Senior Software Engineer"}
    response = client.put(f"/api/v1/jobs/{job_id}", json=update_data)
    assert response.status_code == 200
    assert response.json()["title"] == update_data["title"]

def test_delete_job():
    job_id = 1  # Assuming a job with ID 1 exists
    response = client.delete(f"/api/v1/jobs/{job_id}")
    assert response.status_code == 204
    response = client.get(f"/api/v1/jobs/{job_id}")
    assert response.status_code == 404