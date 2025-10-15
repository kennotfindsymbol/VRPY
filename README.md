# VRPY - VRFY with Python

A python script for enumerating SMTP users via VRFY commands using raw socket connections. Created for studying HackTheBox modules.

## What it does

Sends VRFY commands to SMTP servers to check if usernames exist. Uses direct TCP socket connections to communicate with the SMTP server.

## Requirements
- python3
- a wordlist file (one username per line)

## Usage

```bash
git clone https://github.com/kennotfindsymbol/VRPY.git
cd VRPY
python3 vrpy.py <target_ip> <port> <wordlist_file>
```

**Example:**
```bash
python3 vrpy.py 10.10.11.23 25 ./example.txt
```

**Sample Output:**
```bash
[*] Server banner: 220 InFreight ESMTP v2.11
VRFY anna --> 550 5.1.1 <anna>: Recipient address rejected: User unknown in local recipient table
<SNIP>
VRFY ben --> 550 5.1.1 <ben>: Recipient address rejected: User unknown in local recipient table
VRFY cindy --> 421 4.7.0 mail1 Error: too many errors
[!] Too many errors, sleeping for 10 seconds
[*] Reconnecting...
[*] Server banner: 220 InFreight ESMTP v2.11
VRFY cindy --> 550 5.1.1 <cindy>: Recipient address rejected: User unknown in local recipient table
VRFY david --> 252 2.0.0 david
VRFY eve --> 550 5.1.1 <eve>: Recipient address rejected: User unknown in local recipient table

==================================================
SUMMARY
==================================================
Total tested: 5
Successful: 1
Failed: 4

Valid usernames:
  - david
==================================================
```

## Why sleep() is Needed

The script uses `time.sleep()` in two places:

1. 1-second delay between requests
2. 10-second delay on errors, it will reconnect to the SMTP server and continue the scanv