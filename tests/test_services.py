import pytest
from app.services.search import search_jobs
from app.services.scraper import scrape_jobs

@pytest.fixture
def mock_job_data():
    return [
        {"title": "Software Engineer", "company": "Tech Co", "location": "Remote"},
        {"title": "Data Scientist", "company": "Data Inc", "location": "New York"},
    ]

def test_search_jobs(mock_job_data):
    results = search_jobs("Software Engineer")
    assert len(results) > 0
    assert all(job['title'] == "Software Engineer" for job in results)

def test_scrape_jobs(mocker):
    mocker.patch('app.services.scraper.requests.get', return_value=mock_job_data)
    jobs = scrape_jobs("https://example.com/jobs")
    assert len(jobs) == len(mock_job_data)
    assert jobs[0]['company'] == "Tech Co"