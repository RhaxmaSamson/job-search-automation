from apscheduler.schedulers.background import BackgroundScheduler
from app.services.scraper import scrape_jobs

def start_scheduler():
    scheduler = BackgroundScheduler()
    scheduler.add_job(scrape_jobs, 'interval', minutes=30)  # Adjust the interval as needed
    scheduler.start()

if __name__ == "__main__":
    start_scheduler()