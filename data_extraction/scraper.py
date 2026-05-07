import requests
from bs4 import BeautifulSoup
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def scrape_jobs():
    url = "https://weworkremotely.com/"
    logger.info(f"Scraping {url}")
    
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    }
    
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    
    soup = BeautifulSoup(response.text, "html.parser")
    jobs = []
    
    # WWR jobs are usually in list items within sections with class 'jobs'
    for section in soup.select('section.jobs'):
        for li in section.select('article ul li') or section.select('ul li'):
            # Skip the 'view all' links
            if 'view-all' in li.get('class', []):
                continue
            
            # Find the main link for the job posting
            a_tag = li.find('a', href=lambda href: href and href.startswith('/remote-jobs/'))
            
            if a_tag:
                link = "https://weworkremotely.com" + a_tag['href']
                
                # Company name
                company_elem = a_tag.find(class_=lambda c: c and ('company-name' in c or 'company' in c))
                company = company_elem.text.strip().split('\n')[0].strip() if company_elem else "Unknown Company"
                
                # Title
                title_elem = a_tag.find(class_=lambda c: c and ('title__text' in c or 'title' in c))
                title = title_elem.text.strip().split('\n')[0].strip() if title_elem else "Unknown Title"
                
                # Location
                location_elem = a_tag.find(class_=lambda c: c and ('company-headquarters' in c or 'region' in c))
                location = location_elem.text.strip().split('\n')[0].strip() if location_elem else "Unknown Location"
                
                if title != "Unknown Title":
                    jobs.append({
                        "title": title,
                        "company": company,
                        "location": location,
                        "link": link
                    })
                    
    logger.info(f"Scraped {len(jobs)} jobs from We Work Remotely.")
    return jobs

def scrape_job_description(url):
    logger.info(f"Scraping job description from {url}")
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        }
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")
        
        # WWR job descriptions are usually in a div with class 'listing-container' or 'lis-container__job__content__description'
        container = soup.find('div', class_=lambda c: c and ('lis-container__job__content__description' in c or 'listing-container' in c))
        if not container:
            return "Description not found."
            
        return container.text.strip()
    except Exception as e:
        logger.error(f"Error scraping description for {url}: {e}")
        return ""

if __name__ == "__main__":
    jobs = scrape_jobs()
    for job in jobs[:5]:
        print(job)
