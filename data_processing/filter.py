import logging
import re

logger = logging.getLogger(__name__)

def filter_jobs(jobs, keywords):
    logger.info(f"Filtering {len(jobs)} jobs with keywords: {keywords}")
    filtered = []
    
    # Convert keywords to lowercase for case-insensitive matching
    lower_keywords = [k.lower() for k in keywords]
    
    for job in jobs:
        title_lower = job['title'].lower()
        # Use regex to match whole words only, so 'ai' doesn't match 'chain'
        if any(re.search(r'\b' + re.escape(keyword) + r'\b', title_lower) for keyword in lower_keywords):
            filtered.append(job)
            
    logger.info(f"Found {len(filtered)} matching jobs.")
    return filtered
