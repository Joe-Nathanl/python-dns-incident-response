import csv
import requests
from getpass import getpass
from datetime import datetime

# Helpdesk API connection
url = "http://helpdesk.d522.wgu.internal:5000/api/tickets"

# Enter the API token when prompted
token = getpass("Enter Bearer token: ")

headers = {
    "Authorization": f"Bearer {token}",
    "Content-Type": "application/json"
}

# Devices with unauthorized DNS settings
affected = ["PC2", "PC3", "SVR1", "SVR2"]

# Display date and time
print(datetime.now())

# Test API connection
response = requests.get(url, headers=headers, timeout=10)

print("API connection:", response.status_code)

if response.status_code != 200:
    print(response.text)
    exit()

# Read network devices
with open("network_devices.csv", "r") as file:
    reader = csv.DictReader(file)

    for device in reader:
        name = device["Device Name"]

        # Determine issue type
        if name in affected:
            issue = "Unauthorized DNS configuration: 203.0.113.10"

        elif name == "DNS2":
            issue = "DNS service reported inactive"

        else:
            issue = "DNS incident - configuration review required"

        # Create ticket information
        ticket = {
            "title": f"DNS Incident - {name}",
            "description": f"Device: {name}, Issue: {issue}"
        }

        # Submit ticket
        response = requests.post(
            url,
            headers=headers,
            json=ticket,
            timeout=10
        )

        # Display web service response
        print(name, response.status_code, response.text)

        # Stop if ticket creation fails
        if response.status_code not in [200, 201]:
            break