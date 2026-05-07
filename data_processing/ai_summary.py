import os
import json
from groq import Groq
import logging

logger = logging.getLogger(__name__)

def extract_job_data(job_details):
    api_key = os.environ.get("GROQ_API_KEY", "").strip()
    if not api_key or api_key == "your_groq_api_key_here":
        logger.error("Groq API key is missing or invalid.")
        return None
        
    client = Groq(api_key=api_key)
    
    prompt = f"""
    You are an expert AI data extractor. Extract the following details from the provided job posting.
    Return ONLY a valid JSON object with the exact keys:
    - "Company": The name of the company.
    - "Role": The job title.
    - "Experience_Required": A short string summarizing experience required (e.g., "3+ years", "Senior level", or "Not specified").
    - "Skills_Required": A short comma-separated list of main skills required (e.g., "Python, React, AWS").
    - "Location": The geographic location requirement (e.g., "Remote", "US Only", "Europe", or "Anywhere in the World"). If the provided Location field is just a company name, ignore it and extract the true location from the description.
    
    If information is missing, put "Not specified".

    Job Posting:
    Company: {job_details['company']}
    Title: {job_details['title']}
    Location: {job_details['location']}
    Description:
    {job_details['description']}
    """
    
    logger.info(f"Sending request to Groq API for {job_details['title']}...")
    
    try:
        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "system",
                    "content": "You are a helpful assistant that outputs ONLY valid JSON."
                },
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
            model="llama-3.1-8b-instant", 
            response_format={"type": "json_object"}
        )
        response_text = chat_completion.choices[0].message.content
        data = json.loads(response_text)
        logger.info("Successfully received JSON from Groq API.")
        return data
    except Exception as e:
        logger.error(f"Error generating data: {e}")
        return None
