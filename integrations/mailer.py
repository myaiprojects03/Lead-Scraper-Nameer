import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import logging

logger = logging.getLogger(__name__)

def send_email(summary):
    sender_email = os.environ.get("GMAIL_SENDER_EMAIL")
    app_password = os.environ.get("GMAIL_APP_PASSWORD")
    recipient_email = os.environ.get("GMAIL_RECIPIENT_EMAIL")
    
    if not sender_email or not app_password or not recipient_email or sender_email == "your_email@gmail.com":
        logger.error("Missing email configuration. Please set GMAIL_SENDER_EMAIL, GMAIL_APP_PASSWORD, and GMAIL_RECIPIENT_EMAIL.")
        return
        
    msg = MIMEMultipart()
    msg['From'] = sender_email
    msg['To'] = recipient_email
    msg['Subject'] = "Daily Filtered Job Summary"
    
    # Add body to email
    msg.attach(MIMEText(summary, 'plain'))
    
    try:
        logger.info(f"Connecting to SMTP server to send email to {recipient_email}...")
        # Create server object with SSL option
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        # Login Credentials for sending the mail
        server.login(sender_email, app_password)
        # Send the message
        server.send_message(msg)
        server.quit()
        logger.info("Successfully sent email.")
    except Exception as e:
        logger.error(f"Error sending email: {e}")
