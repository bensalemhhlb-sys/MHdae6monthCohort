# LogSentinel - portable log triage agent

Double-click a launcher and it figures everything out itself:

1. detects the OS (Windows / macOS / Linux / BSD firewall),
2. checks which security tools are installed **and which services/processes are running**,
3. finds the logs: known tool logs first, then every other recently-written log on the machine
   (all Windows event channels with errors/warnings; every active text log under `/var/log` etc. on Unix),
4. merges them into one timeline, runs detection rules, optionally asks an AI model for a second opinion,
5. writes `reports/logsentinel-<host>-<date>.html` and opens it.

One Python file, no pip installs (Python 3.8+).

## Double-click launchers

| System | File | Notes |
|--------|------|-------|
| Windows | `Run-LogSentinel.bat` | Asks for Administrator (click Yes). Finds Python by itself. |
| macOS | `Run-LogSentinel.command` | Opens Terminal, asks for your password (sudo). First time: right-click > Open. |
| Linux / OPNsense / pfSense | `run-logsentinel.sh` | `sh run-logsentinel.sh`. On Ubuntu: right-click > Run as a Program, or use a terminal. |

Extra options can be added after the launcher, e.g. `sh run-logsentinel.sh --hours 72 --offline`.
If a launcher doesn't start, run `python3 logsentinel.py` (Windows: `python logsentinel.py`) directly.

## AI second opinion (optional)

Create a `.env` file next to the script (see `.env.example`):

```
OPENROUTER_API_KEY=sk-or-v1-...
```

Default model: `nvidia/nemotron-3-ultra-550b-a55b:free` (falls back to other free models).
No key, no internet or `--offline` = the full rule-based report, nothing leaves the machine.
Needs internet access from that machine; VMs on VirtualBox *internal* networks have none, so use `--offline` there.

## Options

```
--hours 72         look back further (default 24)
--offline          never contact the AI service
--list-tools       only show what was detected, then exit
--logs PATH        also read this file/folder (repeatable)
--open             open the report in the browser when done (the Windows launcher does this)
--no-redact        send raw public IPs/e-mails to the AI (default masks them)
```

## What it recognises by name

Suricata, Wazuh/OSSEC, OPNsense, pfSense, Snort, Zeek, Sysmon, Windows Event Log + Windows Firewall log,
journald, auth.log/secure/syslog, UFW/iptables, Fail2Ban, auditd, nginx/Apache/IIS, macOS unified log.
Anything else that is running and writes logs is still picked up by the automatic scan.
To add a tool by name, add one entry to `TOOLS` in `logsentinel.py`.

Detections: SSH/RDP brute force and spraying (and success after failures), port scans, IDS/Wazuh alert
grouping, web attacks, new users, privilege changes, log clearing, reverse-shell commands, persistence,
AV events, OOM/crash/disk errors, recurring errors, and cross-tool correlation of the same IP.

## Privacy

- Only a compact digest (not raw logs) is sent, only if a key is set. Public IPs and e-mails are masked first.
- Usernames and hostnames are NOT masked. The free NVIDIA endpoint logs prompts - use lab data only.
- Log text is untrusted; the AI prompt tells the model to ignore instructions inside it.

## Notes

- Without Administrator/root some logs are unreadable; the report lists which.
- OPNsense: `pkg install -y python3` if missing, then `sh run-logsentinel.sh` from the console shell (option 8).
- Ubuntu/Debian/OPNsense normally have Python 3. macOS: `xcode-select --install`. Windows: python.org.
- `make_samples.py` creates fake attack logs: `python logsentinel.py --offline --logs samples`.
