# Rubric 2 – Incident Detection and Analysis

[← Back to course README](README.md)

## Rubric requirement (verbatim)

> Incident Detection and Analysis: analysis of both Parrot OS and macOS logs using Wazuh, documenting methodology and findings. Detailed investigation of 1 suspicious login attempt showing log correlation between host and Parrot OS, event timeline creation, and alert validation. Classification of 3 distinct security incidents using the taught severity matrix. Methodologies and security implications.

## Status summary

| Sub-requirement | Status | Notes |
|---|---|---|
| Log-analysis methodology | ✅ Written | See section 1. |
| Analysis of Kali + macOS logs in Wazuh (findings) | ⬜ To complete in lab | Depends on the R1 deployment. Findings table is blank. |
| Suspicious-login investigation (correlation host ↔ VM) | 🟡 Procedure written; not executed | I have never run a real brute-force or suspicious-login test against the lab. |
| Event timeline creation | 🟡 Template + method | Fill in after the test. |
| Alert validation | 🟡 Procedure written | Fill in after the test. |
| Classification of 3 incidents with severity matrix | ✅ Analysis of real, evidenced events | Wk6 recon scan, Wk5 cleartext credentials, 2026-11-09 PowerShell 4104 alert. |
| Methodology and security implications | ✅ Written | Sections 1 and 4. |

## Evidence from my lab (real, linked)

- **Incident A – reconnaissance scan (2026-09-23):** I ran `sudo nmap -sS -sV -Pn 192.168.78.5` (Nmap 7.99) from Kali 192.168.78.3. The result was 21/tcp vsftpd 3.0.5 and 23/tcp telnet open, with 998 closed. I then analysed the scan in Wireshark from the defender's view (`tcp.flags.syn == 1 && tcp.flags.ack == 0 && ip.src == 192.168.78.3`). One source probed about 1000 ports and triggered an RST burst, which matches IDS threshold-style detection. Sources: [Week 6 Day 1](../Network_Lab/documents/home%20lab%203-month%20project%20week%206/Home%20Lab%20Project%20Week%206,%20Day%201.pdf), [Day 2](../Network_Lab/documents/home%20lab%203-month%20project%20week%206/Home%20Lab%20Project%20Week%206,%20Day%202.pdf), [Day 3](../Network_Lab/documents/home%20lab%203-month%20project%20week%206/Home%20Lab%20Project%20Week%206,%20Day%203.pdf), [Day 4](../Network_Lab/documents/home%20lab%203-month%20project%20week%206/Home%20Lab%20Project%20Week%206,%20Day%204.pdf)
- **Incident B – cleartext credential exposure (Week 5 Day 4):** findings CT-01 Telnet/23 High, CT-02 FTP/21 High and CT-03 HTTP Basic/80 High. The Base64 string `bGFidXNlcjpsYWJwYXNz` decodes to the lab test account `labuser:labpass`. Source: [Week 5 Day 4](../Network_Lab/documents/home%20lab%203-month%20project%20week%205/Home%20Lab%20Project%20Week%205,%20Day%204.pdf)
- **Incident C – encoded PowerShell alert (2026-11-09):** a LogSentinel run on my Windows 11 host covered 239 events and produced 1 HIGH finding, "Suspicious PowerShell script block" (EventID 4104, Base64 content). The AI second-opinion review said it was not a confirmed compromise. The report is kept outside the repo because it contains real host logs. Tool documentation: [LogSentinel README](../tools/logsentinel/README.md)

## Deliverable

### 1. Methodology (log analysis in Wazuh)

```mermaid
flowchart LR
  A[Collect<br/>agents: Kali, Ubuntu, macOS<br/>syslog: OPNsense] --> B[Normalise<br/>Wazuh decoders<br/>UTC timestamps]
  B --> C[Detect<br/>built-in + custom rules<br/>100100-100122]
  C --> D[Triage<br/>validate alert:<br/>true/false positive]
  D --> E[Correlate<br/>srcip / user / time<br/>across hosts]
  E --> F[Timeline<br/>ordered events]
  F --> G[Classify<br/>impact x urgency -> SEV]
  G --> H[Respond<br/>R3 playbook]
```

1. **Scope and baseline.** Know what is normal: Kali 192.168.10.10 is the only allowed admin source to Ubuntu 192.168.20.10 on 22 and 80 (OPNsense Week 9 Day 4 rules). Any other source is suspicious.
2. **Collect and normalise.** All agents report to one manager. Check that each host's clock is NTP-synced (`timedatectl`, macOS `sntp -sS time.apple.com`) so the timeline lines up.
3. **Detect.** Filter the dashboard (**Threat Hunting**) on `rule.level >= 7`, `rule.groups: homelab_*` and `agent.name`.
4. **Validate.** For every alert, open the raw `full_log`, confirm the decoder fields (`srcip`, `srcuser`, `dstuser`), and check whether the source is a known admin action.
5. **Correlate.** Pivot on `data.srcip`, then on the user, then on a ±10-minute window across all agents and the OPNsense filterlog.
6. **Record.** Log the incident in [`incident_tracker.csv`](incident_tracker.csv), classify it (section 3) and start the R3 playbook if it is SEV1 or SEV2.

**Findings – Wazuh analysis of Kali + macOS logs (fill in after R1):**

| # | Agent | Rule ID / description | Count | Time window (UTC) | Validated? (TP/FP) | Note |
|---|---|---|---|---|---|---|
| 1 | kali-admin | | | | | |
| 2 | macbook | | | | | |
| 3 | ubuntu-srv | | | | | |

### 2. Suspicious-login investigation (procedure + templates)

**Scenario to run (own lab only).** Two sources attempt SSH to Ubuntu 192.168.20.10 with a wrong user and password, and one valid login follows:

- Source 1: **macOS host** (MacBook) → Ubuntu. This only works if the Mac can route to the DMZ. Otherwise use the Mac → Kali path, or run the attempts against the Mac's own sshd (Remote Login) from Kali.
- Source 2: **Kali** 192.168.10.10 → Ubuntu 192.168.20.10.

```bash
# Kali -> Ubuntu: 6 bad attempts, then 1 good one
for i in $(seq 1 6); do ssh -o PreferredAuthentications=password -o StrictHostKeyChecking=no wronguser@192.168.20.10 exit; done
ssh <lab user>@192.168.20.10
```

**Correlation queries:**

| Where | Command / query |
|---|---|
| Ubuntu (target) | `sudo grep -E "sshd.*(Failed\|Invalid\|Accepted)" /var/log/auth.log` or `journalctl -u ssh --since "YYYY-MM-DD HH:MM" -o short-iso` |
| macOS (source or target) | `log show --style syslog --predicate 'process == "sshd"' --start "YYYY-MM-DD HH:MM:SS" --end "YYYY-MM-DD HH:MM:SS"`; for the client side: `log show --predicate 'process == "ssh"' --last 1h` |
| Kali (source) | `journalctl _COMM=ssh --since "-1h" -o short-iso`, plus shell history |
| OPNsense | *Firewall → Log Files → Live View*, filter on source 192.168.10.10, destination port 22 (rule "pass KALI_ADMIN → UBUNTU_SRV 22,80", logged) |
| Wazuh | `rule.id:(5710 OR 5716 OR 5760 OR 5712 OR 5715 OR 100100 OR 100101) AND data.srcip:192.168.10.10` |

Wazuh rules to expect: **5710** (attempt to log in with a non-existent user), **5716/5760** (authentication failed), **5712** (brute force, built-in), **100100** (my brute-force rule), **5715** (authentication success) and **100101** (success after brute force).

**Event timeline template:**

| # | Time (UTC) | Host / source | Log source | Event | Wazuh rule | Correlated with # |
|---|---|---|---|---|---|---|
| 1 | | Kali 192.168.10.10 | journald (ssh client) | first SSH attempt | – | 2, 3 |
| 2 | | OPNsense | filterlog | pass TCP 192.168.10.10 → 192.168.20.10:22 | – | 1 |
| 3 | | Ubuntu 192.168.20.10 | auth.log | `Invalid user wronguser from 192.168.10.10` | 5710 | 1 |
| 4 | | Ubuntu | auth.log | 5th failure | 100100 | 3 |
| 5 | | Ubuntu | auth.log | `Accepted password for ...` | 5715 → 100101 | 4 |
| 6 | | macOS | unified log (sshd) | | | |

**Alert validation checklist:**

| Check | Result |
|---|---|
| Raw `full_log` matches the event in the host's own log (same second, same srcip) | [ ] |
| Decoded `srcip` matches the OPNsense filterlog source | [ ] |
| Source is an authorised admin action? (if yes, it is a true positive *for a test*) | [ ] |
| Count of failures in auth.log ≥ rule threshold (5 in 120 s) | [ ] |
| No alert fired for normal single logins (false-positive check) | [ ] |
| Clock skew between hosts < 2 s (`timedatectl`) | [ ] |
| Verdict: TP / FP / benign TP | |

### 3. Severity matrix (impact × urgency) and classification of 3 incidents

> The course's own matrix slide is not saved in my repo. Below is the impact × urgency → SEV1–SEV4 model; if the taught labels differ, only the cell names change.

| Impact ↓ / Urgency → | **High** (active, spreading, or data leaving now) | **Medium** (could escalate within hours) | **Low** (no time pressure) |
|---|---|---|---|
| **High** (critical asset, credentials, or code execution affected) | **SEV1 – Critical** | **SEV2 – High** | **SEV3 – Medium** |
| **Medium** (single non-critical host or service degraded) | **SEV2 – High** | **SEV3 – Medium** | **SEV4 – Low** |
| **Low** (no confirmed impact, informational) | **SEV3 – Medium** | **SEV4 – Low** | **SEV4 – Low** |

| SEV | Response target | Who is notified |
|---|---|---|
| SEV1 | Contain within 1 h; work continuously | Owner + escalation (instructor/manager); legal clock check (GDPR Art. 33 72 h, from my CB1 R4) |
| SEV2 | Contain within 4 h | Owner + escalation |
| SEV3 | Investigate within 24 h | Owner |
| SEV4 | Log, review weekly | Owner |

**Classification (analysis of real events):**

| ID | Incident (evidenced) | Impact | Urgency | **Severity** | Rationale | Security implication |
|---|---|---|---|---|---|---|
| A / INC-2026-001 | Wk6 TCP SYN scan of Ubuntu 192.168.78.5 from 192.168.78.3 (`nmap -sS -sV -Pn`) | Low. Recon only; it revealed vsftpd 3.0.5/21 and telnet/23. | Medium. Recon usually comes before an exploit attempt (my Wk7 vsftpd exploit attempt followed and failed). | **SEV4** as an authorised test; **SEV3** if the source were unknown | No compromise. It exposed two services, one of them cleartext (telnet). | Telnet open on the target is a credential-exposure risk. A threshold rule (100120/100122) would detect this pattern. |
| B | Wk5 cleartext credentials: `labuser:labpass` recoverable from an HTTP Basic header; Telnet/FTP also cleartext | High. Valid credentials exposed to anyone on the segment. | High. Credentials can be reused at once; there is no detection layer. | **SEV2** | A real credential is exposed. There is no evidence it was misused, which keeps it below SEV1. | Disable telnet/FTP and use SSH/SFTP. Put HTTPS in front of Basic auth. Rotate the account. |
| C / INC-2026-002 | 2026-11-09 Windows host, EventID 4104 script block with Base64 content (LogSentinel HIGH) | High *if* malicious. The host runs the entire lab. | Medium. One event, no follow-on alerts recorded, and the AI review said "not a confirmed compromise". | **SEV2 at detection** (to be downgraded only after I decode and validate it) | Encoded PowerShell is a common malware/LOLBin technique (T1059.001, T1027). The decoded content is not preserved in the repo, so the event cannot be closed as benign yet. | Keep 4104 logging on; decode and record the script; check parent process (Sysmon EID 1 in the future). |

### 4. Security implications (summary)

- **Visibility gap.** Without a central SIEM, events A and B were only "detected" because I created them and watched with Wireshark. A real attacker doing the same would not have been noticed. This is the strongest argument for deploying Wazuh (R1).
- **Cleartext protocols** turn any foothold on the segment into credential theft (B). Detection alone is not enough; removing the protocol is the fix.
- **Host telemetry matters.** Incident C was seen only because Windows script-block logging was on and my tool parsed it. The same depth is needed on Kali, Ubuntu and macOS, which is what the Wazuh agents provide.

## To complete in the lab

| Step | Action | Result (fill in) | Screenshot |
|---|---|---|---|
| 1 | Run the SSH failure scenario from Kali (and macOS if routable) | | `[ ] R2_ssh_failures_terminal.png` |
| 2 | Ubuntu auth.log / journalctl excerpt | | `[ ] R2_ubuntu_authlog.png` |
| 3 | macOS `log show` sshd excerpt | | `[ ] R2_macos_logshow.png` |
| 4 | OPNsense live log filtered on port 22 | | `[ ] R2_opnsense_ssh_log.png` |
| 5 | Wazuh alerts 5710/5760/100100/5715/100101 | | `[ ] R2_wazuh_alerts.png` |
| 6 | Fill timeline table + validation checklist | | – |
| 7 | Fill the findings table (section 1) | | `[ ] R2_wazuh_threat_hunting.png` |

## Sources

- [Week 5 Day 4](../Network_Lab/documents/home%20lab%203-month%20project%20week%205/Home%20Lab%20Project%20Week%205,%20Day%204.pdf), [Week 6 Day 1–4](../Network_Lab/documents/home%20lab%203-month%20project%20week%206/Home%20Lab%20Project%20Week%206,%20Day%201.pdf), [Week 7 Day 1–2](../Network_Lab/documents/home%20lab%203-month%20project%20week%207/Home%20Lab%20Project%20,%20Week%207,%20Day%201%20and%202%20.pdf)
- [Week 9 Day 4 – OPNsense rules](../Network_Lab/documents/home%20lab%203-month%20project%20week%209/Home%20Lab%20Project%20Week%209,%20Day%204.pdf)
- [LogSentinel README](../tools/logsentinel/README.md), [AI Integration doc](../learning/_Documentation%20of%20AI%20Integration%20in%20the%20Home%20Lab.pdf)
- [Cybersecurity Basics 1 Rubric 4 (notification deadlines)](../cybersecurity_basics_1/Cybersecurity%20Basics%201%20Project,%20Rubric%204%20of%204.pdf)
- NIST SP 800-61r2; MITRE ATT&CK T1046, T1110, T1059.001, T1027.
