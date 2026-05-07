import os
import gspread
from google.oauth2.service_account import Credentials
import logging

logger = logging.getLogger(__name__)

def log_to_sheets(jobs):
    if not jobs:
        logger.info("No jobs to log.")
        return
        
    credentials_file = os.environ.get("GOOGLE_SHEETS_CREDENTIALS_FILE", "credentials.json")
    sheet_name = os.environ.get("GOOGLE_SHEET_NAME")
    
    if not os.path.exists(credentials_file) or not sheet_name or sheet_name == "your_spreadsheet_name_here":
        logger.error(f"Missing Google Sheets credentials or sheet name. Ensure {credentials_file} exists and GOOGLE_SHEET_NAME is set.")
        return

    try:
        scopes = [
            "https://www.googleapis.com/auth/spreadsheets",
            "https://www.googleapis.com/auth/drive"
        ]
        
        credentials = Credentials.from_service_account_file(credentials_file, scopes=scopes)
        client = gspread.authorize(credentials)
        
        # Open the spreadsheet
        sheet = client.open(sheet_name).sheet1
        
        # Prepare rows
        rows = [
            [
                job.get('Company', 'Unknown'),
                job.get('Role', 'Unknown'),
                job.get('Experience_Required', 'Not specified'),
                job.get('Skills_Required', 'Not specified'),
                job.get('Location', 'Unknown')
            ]
            for job in jobs
        ]
        
        # Append rows
        sheet.append_rows(rows)
        logger.info(f"Successfully appended {len(rows)} rows to Google Sheets.")
    except Exception as e:
        logger.error(f"Error logging to Google Sheets: {e}")
