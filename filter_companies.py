import csv

NORDIC_COUNTRIES = {"Denmark", "Sweden", "Norway", "Finland", "Iceland"}
MIN_EMPLOYEES = 50

with open("companies.csv", newline="") as file:
    for row in csv.DictReader(file):
        name = row["name"]
        country = row["country"].strip()
        employees = int(row["employees"])

        if country in NORDIC_COUNTRIES and employees > MIN_EMPLOYEES:
            print(f"{name} ({country}, {employees} employees)")
