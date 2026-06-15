# Job Search Automation

This project is a job search automation application built using Python and FastAPI. It provides a set of APIs for managing job listings, user authentication, and job searching functionalities.

## Features

- Create, read, update, and delete job listings.
- User authentication for job seekers.
- Job searching capabilities using various criteria.
- Web scraping functionality to gather job listings from different sources.
- Scheduled tasks for periodic job scraping.

## Project Structure

```
job-search-automation
├── app
│   ├── main.py                # Entry point of the FastAPI application
│   ├── api
│   │   └── v1
│   │       ├── endpoints
│   │       │   ├── jobs.py    # Job-related endpoints
│   │       │   └── auth.py    # Authentication-related endpoints
│   │       └── __init__.py
│   ├── core
│   │   ├── config.py          # Configuration settings
│   │   └── logging.py         # Logging configurations
│   ├── db
│   │   ├── base.py            # Base class for database models
│   │   ├── models.py          # Database models
│   │   └── session.py         # Database session management
│   ├── crud
│   │   └── job.py             # CRUD operations for job listings
│   ├── schemas
│   │   └── job.py             # Pydantic schemas for job data
│   ├── services
│   │   ├── search.py          # Job searching functionalities
│   │   └── scraper.py         # Web scraping functionality
│   ├── tasks
│   │   └── scheduler.py        # Scheduled tasks
│   └── utils
│       └── parsers.py         # Utility functions for parsing job data
├── tests
│   ├── conftest.py            # Configuration for pytest
│   ├── test_jobs.py           # Unit tests for job-related endpoints
│   └── test_services.py       # Unit tests for service functions
├── alembic
│   ├── versions                # Migration scripts for database schema changes
│   └── env.py                 # Alembic configuration
├── Dockerfile                  # Instructions for building the Docker image
├── docker-compose.yml          # Services, networks, and volumes for Docker
├── requirements.txt            # Python dependencies
├── pyproject.toml             # Project metadata and dependencies
├── .env.example                # Example of environment variables
├── .gitignore                  # Files and directories to ignore by Git
└── README.md                   # Project documentation
```

## Setup Instructions

1. Clone the repository:
   ```
   git clone <repository-url>
   cd job-search-automation
   ```

2. Create a virtual environment and activate it:
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

4. Set up the environment variables by copying `.env.example` to `.env` and updating the values as needed.

5. Run the application:
   ```
   uvicorn app.main:app --reload
   ```

## Usage

Once the application is running, you can access the API documentation at `http://localhost:8000/docs` to explore the available endpoints and their functionalities.