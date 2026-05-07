import os
from dotenv import load_dotenv
import logging

from data_extraction.scraper import scrape_jobs, scrape_job_description
from data_processing.filter import filter_jobs
from data_processing.ai_summary import extract_job_data
from integrations.sheets import log_to_sheets
from integrations.mailer import send_email

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def main():
    logger.info("Starting Lead Scraper Pipeline")
    
    # Load environment variables
    dotenv_path = os.path.join(os.path.dirname(__file__), '.env')
    load_dotenv(dotenv_path)
    
    # Define keywords
    keywords = ["AI", "Artificial Intelligence"]
    
    # Step 1: Scrape jobs
    jobs = scrape_jobs()
    
    # Step 2: Filter jobs
    filtered_jobs = filter_jobs(jobs, keywords)
    
    # Get top 15 jobs
    top_jobs = filtered_jobs[:15]
    
    if not top_jobs:
        logger.info("No jobs matched the criteria. Pipeline finished.")
        return
        
    extracted_data_list = []
    
    for job in top_jobs:
        # Deep scrape description
        description = scrape_job_description(job['link'])
        job['description'] = description
        
        # Extract data using AI
        extracted_data = extract_job_data(job)
        if extracted_data:
            extracted_data_list.append(extracted_data)
            
    if not extracted_data_list:
        logger.error("No data extracted by AI.")
        return
        
    # Format summary for email
    email_summary = "Daily Top Filtered Jobs\n\n"
    for data in extracted_data_list:
        email_summary += f"Company: {data.get('Company', 'Unknown')}\n"
        email_summary += f"Role: {data.get('Role', 'Unknown')}\n"
        email_summary += f"Location: {data.get('Location', 'Unknown')}\n"
        email_summary += f"Experience Required: {data.get('Experience_Required', 'Not specified')}\n"
        email_summary += f"Skills Required: {data.get('Skills_Required', 'Not specified')}\n"
        email_summary += "-" * 40 + "\n"
        
    print("\n--- AI Extracted Data ---")
    print(email_summary)
    print("-------------------------\n")
    
    # Step 4: Log to Sheets
    log_to_sheets(extracted_data_list)
    
    # Step 5: Send Email
    send_email(email_summary)
    
    logger.info("Pipeline execution completed.")

if __name__ == "__main__":
    main()
