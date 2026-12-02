# LogSentinel - Test Results

Date: 2026-11-05
Host tested: Windows 11 (not elevated), Python 3.15
Command: `python logsentinel.py --logs samples --out samples/report_ai.html`
Report produced: `samples/report_ai.html`

## Test data

`make_samples.py` generates a fake attack from one IP (203.0.113.50) against a web server (192.168.1.10):

| File | Format | Content |
|------|--------|---------|
| `auth.log` | syslog | 30 failed SSH logins, a successful login, new user `backdoor`, sudo running `/tmp/x.sh`, an out-of-memory kill |
| `eve.json` | Suricata EVE JSON | 12 Nmap scan alerts, 1 reverse-shell malware alert, 50 flow records (noise) |
| `alerts.json` | Wazuh JSON | level-12 auth alert, level-7 `/etc/passwd` integrity change |
| `filter.log` | OPNsense filterlog | 39 blocked packets to 39 different ports |
| `access.log` | nginx | 6 SQL injection requests (sqlmap), 60 requests returning 404 |

The real Windows Event Log of the test PC was also collected (about 40 events), so the run mixes real and fake data.

## Results

- 175 events collected from 2 sources, 22 findings (4 critical, 5+ high, rest medium/low).
- Rule engine detected: password spraying, successful login after failures (possible compromise),
  port scan, Suricata/Wazuh alerts, SQL injection, web scanning, new user, sudo from /tmp,
  out-of-memory, scanner user-agent.
- Cross-tool correlation: the attacker IP was linked across 5 sources (firewall, suricata, syslog, wazuh, web).
- AI step (`nvidia/nemotron-3-ultra-550b-a55b:free` via OpenRouter): produced a summary, an attack narrative
  and extra findings. It also flagged real issues on the test PC (Defender scans aborting, BitLocker error,
  Secure Boot update failure). AI findings are labelled "AI - verify".
- Failure handling: an invalid API key produced a clean rule-based report (HTTP 401 shown in output).

## Bugs found and fixed during testing

1. `--logs` paths crashed (extra argument to `parse_file`) - fixed.
2. SQL injection rule missed `%20`-encoded payloads - fixed.
3. Files from `--logs` were all tagged "custom", blocking correlation - tool is now inferred from content.
4. Documentation-range IPs were labelled "internal host" - fixed.
5. Fallback model list included audio/preview models - filtered out.
6. AI replies were truncated at 2500 tokens and discarded - limit raised to 8000, replies shortened,
   truncated output is salvaged, empty replies fall back to the next model.

## Not tested yet

- Running inside the Ubuntu, Kali and OPNsense VirtualBox VMs (Linux/BSD log paths only checked against the fake logs).
- macOS.
- Windows Security log (needs an Administrator PowerShell).
- Real Suricata/Wazuh output from the lab (field names follow the standard formats but are unverified on real data).

## Next test

Copy `logsentinel-portable.zip` into each VM, run `sudo python3 logsentinel.py --hours 72 --offline`,
and check the "Detected tools" table in each report.