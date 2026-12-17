"""D1: Read DNS2's service status without changing anything."""
import subprocess
from datetime import datetime

SERVER = "ubuntu@10.10.10.20"
SSH = ["ssh", "-o", "ConnectTimeout=10"]

def log(message):
    print(datetime.now().astimezone().isoformat(timespec="seconds"), message, flush=True)

def check_dns():
    log(f"Checking BIND9 on DNS2 ({SERVER})")
    result = subprocess.run(
                SSH + [SERVER, "systemctl show named.service -p Id -p LoadState -p ActiveState -p SubState"],
        stdout=subprocess.PIPE, text=True
    )
    if result.returncode != 0:
        raise SystemExit("Could not check DNS2. Read the SSH or systemctl error above.")

    # Convert lines such as ActiveState=inactive into a Python dictionary.
    fields = dict(line.split("=", 1) for line in result.stdout.splitlines() if "=" in line)
    print(result.stdout.strip())
    if fields.get("LoadState") != "loaded":
        raise SystemExit("BIND9 unit not confirmed. Check the service name on DNS2.")

    state = fields.get("ActiveState")
    if state in ("inactive", "failed"):
        log("DOWN: BIND9 is not running.")
        return "down"
    if state == "active" and fields.get("SubState") == "running":
        log("UP: BIND9 is active (running).")
        return "up"
    raise SystemExit("Service state unclear. Check again before proceeding.")

# Run the check only when this file is launched directly.
if __name__ == "__main__":
    check_dns()