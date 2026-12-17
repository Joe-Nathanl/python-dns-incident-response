import smtplib
from email.message import EmailMessage
from datetime import datetime

# Configure email server
server = "smtp.d522.wgu.internal"
port = 1025

# Create email
msg = EmailMessage()

msg["From"] = "admin@d522.wgu.internal"
msg["To"] = "stakeholders@d522.wgu.internal"
msg["Subject"] = "URGENT: Device Compromise Detected—Immediate Attention Required"

# Incident notification
msg.set_content("""
Dear Stakeholders,

This is an automated alert regarding a DNS security
incident identified during the recent network investigation.

The following devices were identified with unauthorized
DNS configurations pointing to 203.0.113.10.

Device Name: PC2
IP Address: 192.168.20.101
Service: DNS

Device Name: PC3
IP Address: 192.168.30.101
Service: DNS

Device Name: SVR1
IP Address: 192.168.20.210
Service: DNS

Device Name: SVR2
IP Address: 192.168.30.210
Service: DNS

Additionally, the DNS service on DNS2 (10.10.10.20)
was found to be inactive.

Last Checked: December 14, 2026 (UTC)

Immediate investigation and remediation are recommended
to prevent further impact.

If you have any questions or require additional
information, please contact the IT support team.

Best regards,
Network Monitoring System
""")

# Send email
with smtplib.SMTP(server, port) as smtp:
    smtp.send_message(msg)

print(datetime.now())
print("Incident alert accepted by SMTP server.")