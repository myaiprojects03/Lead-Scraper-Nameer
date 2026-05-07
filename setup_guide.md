# API Key Setup Guide

Here is a step-by-step guide to setting up the credentials for your Lead Scraper Pipeline. All these values should be placed in the `.env` file (you can rename `.env.example` to `.env` or create a new `.env` file).

## 1. Groq API Key
1. Go to the [Groq Console](https://console.groq.com/keys).
2. Create an account or log in.
3. Click on **Create API Key**.
4. Copy the generated key.
5. Open your `.env` file and replace `your_groq_api_key_here` with this key.

## 2. Google Sheets Credentials
This is the most complex step. You need a Service Account to act as a "bot" that edits your spreadsheet.
1. Go to the [Google Cloud Console](https://console.cloud.google.com/).
2. Create a new project (or select an existing one).
3. In the search bar at the top, type "Google Sheets API" and select it. Click **Enable**.
4. In the search bar again, type "Google Drive API" and select it. Click **Enable**.
5. Go to **APIs & Services > Credentials** (on the left sidebar).
6. Click **Create Credentials** at the top, and select **Service account**.
7. Give it a name (e.g., "lead-scraper-bot") and click **Create and Continue**, then **Done**.
8. In the "Service Accounts" list at the bottom, click the email address of the account you just created.
9. Go to the **Keys** tab -> **Add Key** -> **Create new key**. Select **JSON** and click **Create**.
10. This will download a `.json` file to your computer. Rename this file to `credentials.json` and move it into the `Lead_Scraper-Nameer` project folder.
11. **IMPORTANT**: Open the `credentials.json` file, find the `client_email` address, and copy it. Go to your Google Spreadsheet, click **Share**, and share the sheet with this email address as an **Editor**.
12. Finally, in your `.env` file, set `GOOGLE_SHEET_NAME` to the exact name of your spreadsheet.

## 3. Gmail App Password
To send emails programmatically, you need an App Password (your normal Google password won't work).
1. Go to your [Google Account Security page](https://myaccount.google.com/security).
2. Ensure **2-Step Verification** is turned on.
3. Under the "How you sign in to Google" section, click on **2-Step Verification**.
4. Scroll to the bottom and click on **App passwords**.
5. Give the app a name (e.g., "Python Scraper") and click **Create**.
6. Google will show you a 16-character password in a yellow box. Copy this password (without spaces).
7. Open your `.env` file and paste it for `GMAIL_APP_PASSWORD`. Also, fill in `GMAIL_SENDER_EMAIL` and `GMAIL_RECIPIENT_EMAIL`.
