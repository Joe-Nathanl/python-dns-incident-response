"""D2: Restart a stopped BIND9 service, then verify its state."""
import subprocess
from D1_check_dns import SERVER, SSH, check_dns, log

# Recheck first in case the service recovered since D1.
if check_dns() != "down":
    raise SystemExit("Already running. No restart needed.")

input("Save your DOWN screenshot, then press Enter to restart DNS2's BIND9 service. ")
log("DNS2: executing sudo systemctl restart named.service")
# -t allows sudo to ask for the lab password in the terminal.
result = subprocess.run(SSH + ["-t", SERVER, "sudo systemctl restart named.service"])
if result.returncode != 0:
    raise SystemExit("Restart command failed. Run D1 to check the current state.")

log("Restart command finished. Checking BIND9 again.")
if check_dns() != "up":
    raise SystemExit("BIND9 is still down. Check the DNS2 service logs.")
