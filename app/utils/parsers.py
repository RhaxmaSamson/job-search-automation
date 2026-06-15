def parse_job_data(job_data):
    # Function to parse job data from a given source
    parsed_data = {
        "title": job_data.get("title"),
        "company": job_data.get("company"),
        "location": job_data.get("location"),
        "description": job_data.get("description"),
        "date_posted": job_data.get("date_posted"),
        "url": job_data.get("url"),
    }
    return parsed_data

def parse_search_response(response):
    # Function to parse the search response from the job API
    jobs = []
    for item in response.get("jobs", []):
        jobs.append(parse_job_data(item))
    return jobs

def validate_job_data(job_data):
    # Function to validate job data before processing
    required_fields = ["title", "company", "location", "description", "date_posted", "url"]
    for field in required_fields:
        if field not in job_data:
            raise ValueError(f"Missing required field: {field}")
    return True