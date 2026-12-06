import csv
import json
import urllib.request

# 1. Read the key from .env (never printed)
key = None
with open(".env") as file:
    for line in file:
        if line.startswith("HUBSPOT_SERVICE_KEY="):
            key = line.split("=", 1)[1].strip().strip('"').strip("'")

# 2. Ask HubSpot for up to 100 companies, with only the 3 fields we need
url = ("https://api.hubapi.com/crm/v3/objects/companies"
       "?limit=100&properties=name,country,numberofemployees")
request = urllib.request.Request(url, headers={
    "Authorization": f"Bearer {key}",
    "Accept": "application/json",
})
with urllib.request.urlopen(request) as response:
    data = json.load(response)

# 3. Print the raw JSON
print(json.dumps(data, indent=2))

# 4. Save the clean CSV (blank cell when a field is missing)
with open("hubspot_companies.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["name", "country", "employees"])
    for company in data["results"]:
        props = company["properties"]
        writer.writerow([props.get("name") or "",
                         props.get("country") or "",
                         props.get("numberofemployees") or ""])

print(f"\nSaved {len(data['results'])} companies to hubspot_companies.csv")
if data.get("paging", {}).get("next"):
    print("WARNING: you have more than 100 companies. Only the first 100 were saved.")
