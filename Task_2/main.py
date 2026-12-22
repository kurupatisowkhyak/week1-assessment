import csv
import json
import os
import requests
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok=True)

# Load environment variable
load_dotenv(BASE_DIR / ".env")
api_key = os.getenv("API_KEY")
print("API key loaded:", "Yes" if api_key else "No")

# Read employee CSV
with open(DATA_DIR / "employees.csv", "r", newline="") as file:
    employees = list(csv.DictReader(file))

print("Rows read:", len(employees))

# Save employees as JSON
with open(OUTPUT_DIR / "employees.json", "w") as file:
    json.dump(employees, file, indent=4)

# Find high earners
high_earners = [
    emp for emp in employees if int(emp["salary"]) > 50000
]

with open(OUTPUT_DIR / "high_earners.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=employees[0].keys())
    writer.writeheader()
    writer.writerows(high_earners)

print("High earners:", len(high_earners))

# Fetch API users
url = "https://jsonplaceholder.typicode.com/users"

try:
    response = requests.get(url, timeout=5)
    response.raise_for_status()
    users = response.json()

    for user in users[:3]:
        print(user.get("id"), "-", user.get("name"), "-", user.get("email"))

    user_details = []

    for user in users:
        address = user.get("address", {})
        company = user.get("company", {})

        user_details.append({
            "id": user.get("id"),
            "name": user.get("name"),
            "email": user.get("email"),
            "city": address.get("city"),
            "company": company.get("name")
        })

    with open(OUTPUT_DIR / "users.json", "w") as file:
        json.dump(user_details, file, indent=4)

except requests.exceptions.Timeout:
    print("Error: Request timed out")
except requests.exceptions.ConnectionError:
    print("Error: Connection failed")
except requests.exceptions.HTTPError as error:
    print("HTTP Error:", error)

# Handle 404 response
try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users/9999",
        timeout=5
    )

    if response.status_code == 404:
        print("/users/9999 -> 404 Not found")
    else:
        response.raise_for_status()

except requests.exceptions.Timeout:
    print("Error: Request timed out")
except requests.exceptions.ConnectionError:
    print("Error: Connection failed")
except requests.exceptions.HTTPError as error:
    print("HTTP Error:", error)