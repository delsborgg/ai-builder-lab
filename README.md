# HubSpot company export

## What it does
It pulls company data from HubSpot via its API. It prints HubSpot's raw answer (JSON) on screen and saves a CSV file with each company's name, country and number of employees. It cannot change anything in HubSpot; it only reads.

## How to run it
In Terminal, inside the ai-builder-lab folder:

    python3 fetch_hubspot_companies.py

## What you need first
- Python 3 on your Mac
- A HubSpot service key, saved in a file called .env as HUBSPOT_SERVICE_KEY
- Never write the key in the code. .gitignore makes sure .env is never uploaded to GitHub.

## What I learned
- The result is only as good as the data. If a field is empty or wrong in HubSpot, the export is too. The script does exactly what you tell it to.
- As a sales engineer, I can pull HubSpot data for reports on activity and company status quickly, which saves a lot of time.