import csv
import subprocess

# Enter current DHCP addresses
dhcp = {
    "PC1": "",
    "PC2": "",
    "PC3": "",
    "PC4": ""
}

# Read network devices
with open("network_devices.csv", "r") as file:
    reader = csv.DictReader(file)

    for device in reader:
        name = device["Device Name"]
        ip = device["Device Address"]
        username = device["Username"]

        # Assign DHCP addresses
        if ip == "DHCP":
            ip = dhcp[name]

        # Skip devices without IP addresses
        if ip == "None" or ip == "":
            print(name, "- No IP available")
            continue

        # Ping each device
        ping = subprocess.run(
            ["ping", "-c", "1", "-W", "2", ip],
            capture_output=True
        )

        if ping.returncode == 0:
            status = "Reachable"
        else:
            status = "No response"

        # Check DNS settings
        dns = "Not checked"

        if device["OS"] == "Ubuntu" and status == "Reachable":
            result = subprocess.run(
                ["ssh", f"{username}@{ip}",
                 "resolvectl dns 2>/dev/null || grep '^nameserver' /etc/resolv.conf"],
                capture_output=True,
                text=True
            )

            dns = result.stdout.strip() or "DNS check failed"

        # Print device information
        print(name, ip, status, dns)