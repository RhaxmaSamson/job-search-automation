from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import time

class JobScraper:
    def __init__(self, url):
        self.url = url
        self.driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))

    def scrape_jobs(self):
        self.driver.get(self.url)
        time.sleep(3)  # Allow time for the page to load
        soup = BeautifulSoup(self.driver.page_source, 'html.parser')
        jobs = self.extract_jobs(soup)
        self.driver.quit()
        return jobs

    def extract_jobs(self, soup):
        job_listings = []
        for job_card in soup.find_all('div', class_='job-card'):
            title = job_card.find('h2', class_='job-title').text.strip()
            company = job_card.find('div', class_='company-name').text.strip()
            location = job_card.find('div', class_='job-location').text.strip()
            job_listings.append({
                'title': title,
                'company': company,
                'location': location
            })
        return job_listings

# Example usage:
# scraper = JobScraper('https://example.com/jobs')
# job_data = scraper.scrape_jobs()
# print(job_data)