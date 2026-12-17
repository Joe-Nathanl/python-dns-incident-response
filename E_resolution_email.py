"""D522 Part E - Send the resolution notice to the lab inbox."""
import smtplib
from datetime import datetime
from email.message import EmailMessage

# Example addresses. Use the lab's assigned addresses if provided.
sender = "admin@d522.wgu.internal"
recipient = "stakeholders@d522.wgu.internal"

# Devices from the D4 results, plus the DNS server restored in D2.
devices = {
    "PC2": "192.168.20.101",
    "PC3": "192.168.30.101",
    "SVR1": "192.168.20.210",
    "SVR2": "192.168.30.210",
}
device_list = "DNS2 (10.10.10.20) - BIND9 service restarted and running."
for name, ip in devices.items():
    device_list += f"\n{name} ({ip}) - DNS settings corrected."

# Fill in the WGU resolution notification template.
message = EmailMessage()
message["From"] = sender
message["To"] = recipient
message["Subject"] = "RESOLVED: DNS Service Issue and Device Compromise—All Issues Remediated"
message.set_content(f"""Dear Stakeholders,

This is an automated notification to inform you that the DNS service issue and all related device compromises have been successfully resolved. The following devices were affected and have now been remediated:

{device_list}

The four devices now use the internal DNS servers 10.10.10.10 and 10.10.10.20 in place of the unauthorized resolver 203.0.113.10.

No further action is required at this time. If you have any questions or concerns, please contact the IT support team.

Thank you for your attention.

Best regards,
Network Monitoring System
""")

def timestamp():
    return datetime.now().astimezone().isoformat(timespec="seconds")

print(timestamp(), "Part E | Resolution email preview")
print("To:", recipient)
print(message["Subject"])
print(device_list)
answer = input("Verified DNS resolution on all affected devices? Type SEND to email the lab: ")
if answer.strip() != "SEND":
    raise SystemExit("Email not sent.")

# Submit one message to the lab SMTP service.
try:
    with smtplib.SMTP("smtp.d522.wgu.internal", 1025, timeout=15) as smtp:
        refused = smtp.send_message(message)
        if refused:
            raise SystemExit("Recipient refused. Check the lab address.")
        print(timestamp(), "SMTP accepted the resolution email for", recipient)
except OSError as error:
    raise SystemExit(f"SMTP error: {error}. Check the lab inbox before retrying.")

print(device_list)
print("Check MailHog at http://mail.d522.wgu.internal:8025/")
