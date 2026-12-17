# DNS incident response with Python

In a simulated network incident, I restored a stopped BIND9 service and corrected DNS settings on four Linux hosts. I used Python to check device status, create helpdesk tickets, and verify the changes over SSH.

**The key finding was that a successful ping could hide a DNS problem.** DNS2 answered pings while its DNS service was stopped. Two application servers also answered pings while pointing to an unauthorized resolver.

## Investigation and recovery

| System | What I found | What I verified |
| --- | --- | --- |
| DNS2 | The host was reachable, but `named.service` was inactive. | After the restart, systemd reported `active (running)`. |
| PC2 and PC3 | Both workstations had an unauthorized nameserver in `/etc/resolv.conf`. | The script backed up each file and read back both approved resolver addresses after the update. |
| SVR1 and SVR2 | Both servers used the same unauthorized resolver as the workstations. | The script verified the corrected resolver entries on both servers. |

I queried both internal DNS servers after the restart. Both answered, but the test hostname returned an unexpected external alias. I would confirm the intended record with the zone owner and repeat the lookup from each affected host before closing the incident. The evidence does not establish how the resolver settings changed.

## How the scripts work

| Script | Purpose |
| --- | --- |
| [B1_devices.py](B1_devices.py) | Read the CSV inventory and print device names. |
| [B2_check_devices.py](B2_check_devices.py) | Ping devices with known addresses and inspect Linux DNS settings over SSH where supported. |
| [C1_send_alert.py](C1_send_alert.py) | Send an incident alert through the lab SMTP server. |
| [C2_create_tickets.py](C2_create_tickets.py) | Prompt for a bearer token, check the helpdesk API, and submit a ticket for each inventory row. |
| [D1_check_dns.py](D1_check_dns.py) | Check whether systemd recognizes the BIND9 service and report its state. |
| [D2_restart_dns.py](D2_restart_dns.py) | Reuse the status check, ask for confirmation when the service is down, restart it, and verify the result. |
| [D4_fix_devices.py](D4_fix_devices.py) | Back up and update regular resolver files on four designated hosts. Skip symbolic links. |
| [E_resolution_email.py](E_resolution_email.py) | Ask the operator to confirm verification before sending a resolution summary. |

## Try the inventory locally

Use Python 3 on Linux. From the project directory, save this fictional example as `network_devices.csv`. The original lab inventory is omitted.

```csv
Device Name,Device Address
dns-demo,192.0.2.10
workstation-demo,DHCP
switch-demo,None
```

Run the inventory reader with `python3 B1_devices.py`. It reads the file locally and prints the following names.

```text
dns-demo
workstation-demo
switch-demo
```

## Running the full workflow

Use an isolated lab that you administer. Several scripts contain fixed hostnames, accounts, addresses, and recipients. Review each script before running it. Changing the CSV alone will leave the remediation targets unchanged.

- **Connectivity** — Install the Linux `ping` and OpenSSH clients. Replace DHCP placeholders with verified current addresses to include those devices in connectivity checks. Exclude mail-only endpoints from SSH checks.
- **Ticketing** — Install Requests with `python3 -m pip install requests` in a virtual environment. Enter the lab token at the prompt. Repeating the script can create duplicate tickets.
- **Remediation** — The DNS server needs systemd and BIND9. Remote updates require SSH access, Python 3 on the endpoints, and appropriate sudo permissions. Check who manages each resolver file before editing it.
- **Notifications** — Point both mail scripts at a test inbox. The alert script sends immediately. The resolution script relies on the operator to verify recovery before typing `SEND`.

## What I would improve next

1. Resolve DHCP inventory entries from current leases so the initial check covers workstations automatically.
2. Test a known internal hostname against its expected address from each endpoint before allowing the resolution email.
3. Check that DNS settings survive a lease renewal and reboot. A successful file update only verifies the current contents.
