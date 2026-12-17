"""D4: Correct the four static resolver files in the D522 lab."""
import shlex
import subprocess
from datetime import datetime

# Check these addresses against your current lab before running.
devices = {
    "PC2": "192.168.20.101",
    "PC3": "192.168.30.101",
    "SVR1": "192.168.20.210",
    "SVR2": "192.168.30.210",
}

# This small Python program runs on each device through SSH.
repair = r'''
import socket
import sys
import shutil
import os
import tempfile
from pathlib import Path

expected = sys.argv[1]
actual = socket.gethostname().split(".")[0].upper()
if actual != expected:
    sys.exit(f"Wrong host: expected {expected}, reached {actual}. No change.")

path = Path("/etc/resolv.conf")
if path.is_symlink() or not path.is_file():
    sys.exit("Expected a regular resolver file. No change.")

old = path.read_text()
new = "nameserver 10.10.10.10\nnameserver 10.10.10.20\n"
print("BEFORE on", actual)
print(old.strip())

if old == new:
    print("Already configured. No change.")
    sys.exit(0)
if old.strip().split() != ["nameserver", "203.0.113.10"]:
    sys.exit("Unexpected contents. Review before changing this file.")

# Save a unique backup, then replace the file in one operation.
with tempfile.NamedTemporaryFile(dir=path.parent, prefix="resolv.conf.D4-", delete=False) as backup:
    backup.write(old.encode())
print("Backup:", backup.name)

with tempfile.NamedTemporaryFile(dir=path.parent, delete=False, mode="w") as temp:
    temp.write(new)
os.chmod(temp.name, 0o644)
os.replace(temp.name, path)

after = path.read_text()
if after != new:
    shutil.copyfile(backup.name, path)
    sys.exit("Verification failed. Original contents restored.")
print("AFTER on", actual)
print(after.strip())
print("SUCCESS: DNS settings updated and verified on", actual)
'''

def log(message):
    print(datetime.now().astimezone().isoformat(timespec="seconds"), message, flush=True)

if __name__ == "__main__":
    for name, ip in devices.items():
        log(f"D4 | {name} | {ip}")
        command = "sudo python3 -c " + shlex.quote(repair) + " " + name
        result = subprocess.run(["ssh", "-t", "-o", "ConnectTimeout=10",
                                 f"ubuntu@{ip}", command])
        if result.returncode:
            log(f"{name}: update unconfirmed. Check the message above.")
        else:
            log(f"{name}: resolver file verified.")
        input("Take a dated screenshot, then press Enter to continue. ")
