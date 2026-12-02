# Rubric 3: Demonstrate SOC Fundamentals

## Rubric requirement (verbatim)

> Demonstrate SOC Fundamentals: at least 3 SOC roles and responsibilities; configure 1 monitoring tool and show at least 2 types of network activity monitored; 2 different alerts generated, investigated, and resolved; analysis of at least 1 threat and how it was detected with SOC tools.

## Status summary

| Sub-requirement | Status | Notes |
|-----------------|--------|-------|
| >= 3 SOC roles and responsibilities | ✅ | Section A (5 roles) |
| 1 monitoring tool configured | ✅ | LogSentinel, real runs on host "Haitham" 2026-11-09 to 2026-11-23 |
| >= 2 types of activity monitored | 🟡 | Host auth/PowerShell/system events (real); network scan traffic (real, Wireshark Wk6); firewall-log scan detection tested on synthetic data only |
| 2 alerts generated, investigated, resolved | 🟡 | 2 real HIGH alerts investigated; final manual confirmation still to record |
| Threat analysis and detection with SOC tools | ✅ | Wk6 Nmap SYN scan seen from the defender side in Wireshark |
| Screenshots | ⬜ | Checklist below |

## Evidence from my lab (real, linked)

- LogSentinel source, configuration options and rules: [logsentinel.py](../tools/logsentinel/logsentinel.py), [README.md](../tools/logsentinel/README.md), test run [TEST-RESULTS.md](../tools/logsentinel/TEST-RESULTS.md)
- Report history (2026-11-09: 239 events rules-only 0/1/5/6; 2026-11-09 AI run 489 events; 2026-11-14 666 events; 2026-11-23 564 events 0/1/6/11): [AI integration document](../learning/_Documentation%20of%20AI%20Integration%20in%20the%20Home%20Lab.pdf)
- Wireshark scan analysis: [Week 6 Day 2](../Network_Lab/documents/home%20lab%203-month%20project%20week%206/Home%20Lab%20Project%20Week%206,%20Day%202.pdf), [Week 6 Day 3](../Network_Lab/documents/home%20lab%203-month%20project%20week%206/Home%20Lab%20Project%20Week%206,%20Day%203.pdf), [Week 6 Day 4](../Network_Lab/documents/home%20lab%203-month%20project%20week%206/Home%20Lab%20Project%20Week%206,%20Day%204.pdf)
- Firewall-side visibility after hardening: [Week 11 Day 1](../Network_Lab/documents/home%20lab%203-month%20project%20week%2011/Home%20Lab%20Project%20Week%2011,%20Day%201.pdf)

## Deliverable

### A. SOC roles and responsibilities

| Role | Responsibilities | In my lab I act as this when... |
|------|------------------|---------------------------------|
| Tier 1 SOC analyst | Watch queues, triage alerts, close false positives, escalate real ones with notes | Reading the LogSentinel report and sorting findings by severity |
| Tier 2 incident responder | Deep investigation, scoping, containment and eradication | Decoding the 4104 script block, checking TPM/BitLocker status |
| Tier 3 threat hunter | Proactive searches for threats the rules miss, uses threat intel and ATT&CK | Hunting in Wireshark captures for scan patterns |
| Detection engineer | Writes and tunes rules, reduces noise | Writing LogSentinel regex rules and fixing the `%20` SQLi bug (TEST-RESULTS) |
| SOC manager | Staffing, metrics, procedures, reporting to management | Owning this documentation and the review cadence |

### B. Monitoring tool: LogSentinel configuration

| Setting | Value I use |
|---------|-------------|
| Look-back window | `--hours 24` (default) and 6 h for quick checks |
| Mode | Rules-only (`--offline`) or AI-assisted (OpenRouter, free model) |
| Privacy | Redaction of public IPs and emails before any AI call (default on) |
| API key | From environment / `.env`, never committed (`.env.example` only in repo) |
| Privilege | Elevated PowerShell for the Security log (the 2026-11-09 rules-only runs were "Limited") |
| Output | Self-contained HTML report, kept outside the repo |

Activity types monitored:

| Activity type | Source | Evidence |
|---------------|--------|----------|
| Host execution / script activity | Windows PowerShell Operational 4104 | Real: 2026-11-09 alert |
| Platform / system security health | BitLocker, Crypto-NCrypt, Secure Boot events | Real: 2026-11-23 alert, 2026-11-09 AI run (Secure Boot SBAT, VSS aborts) |
| Authentication (brute force, success after failure) | auth.log / 4625 / 4624 | Synthetic test only (TEST-RESULTS) |
| Network reconnaissance (port scan) | OPNsense filterlog; Wireshark | Rule tested on synthetic filter.log; real scan traffic analysed in Wireshark (Wk6) |

### C. Two alerts investigated and resolved

#### Alert 1: "Suspicious PowerShell script block" (HIGH), 2026-11-09

| Step | Detail |
|------|--------|
| Generated | LogSentinel rule `psbad` matched EventID 4104 with Base64 content |
| Investigation | Same report: 0 critical, this was the only high; AI-assisted run reviewed the host data |
| Finding | AI review: not a confirmed compromise |
| Resolution | Closed as "benign pending confirmation"; follow-up: decode the script and record the source |

#### Alert 2: "Platform crypto/TPM subsystem degradation (AI - verify)" (HIGH), 2026-11-23

| Step | Detail |
|------|--------|
| Generated | AI-assisted run, 564 events; based on BitLocker EventID 24641 and Crypto-NCrypt EventID 1 |
| Investigation | Correlated with earlier runs (2026-11-09 Secure Boot update failure; 2026-11-14 BitLocker key error) showing a recurring platform issue rather than an attack |
| Finding | Non-malicious platform health problem; PushNotification, LiveId and AppX warnings identified as noise |
| Resolution | Reclassified from security incident to IT health ticket; remediation `tpm.msc`, `manage-bde -status` |

### D. Threat analysis: TCP SYN port scan seen by the defender

| Item | Analysis |
|------|----------|
| Threat | Network reconnaissance (ATT&CK T1046) |
| Event | Wk6: `sudo nmap -sS` from Kali 192.168.78.3 against Ubuntu 192.168.78.5 |
| SOC tool | Wireshark on the host-only interface, capture filter `host 192.168.78.5` |
| Detection logic | Display filter `tcp.flags.syn == 1 && tcp.flags.ack == 0 && ip.src == 192.168.78.3` shows a burst of SYNs to many ports; `tcp.flags.reset == 1 && ip.src == 192.168.78.5` shows the RST flood from 998 closed ports; SYN-ACK only from open 21 and 23; Kali answers SYN-ACK with RST (half-open) |
| Quantification | Statistics > Conversations: one source, about 1,000 ports, one destination |
| Automated equivalent | LogSentinel port-scan rule: >= 15 blocked ports or >= 10 targets from one source (high) on firewall logs |
| After hardening | Wk11: from Kali 192.168.10.10 to 192.168.20.10, ping and scans got "(no response found!)", i.e. the firewall dropped them |
| Verdict / response | Authorised test traffic in my lab. In production: confirm authorisation, block source, monitor for exploitation of 21/23 |

## To complete in the lab

- [ ] Screenshot of each alert in the LogSentinel HTML report (crop or blur host details): R3_alert1_4104.png, R3_alert2_tpm.png
- [ ] Screenshot: R3_wireshark_syn_filter.png and R3_wireshark_conversations.png
- [ ] Optional real firewall-log test: on OPNsense run `sh run-logsentinel.sh` (Python installed with `pkg install -y python3`) after a scan from Kali, and record whether the port-scan rule fires

| Check | Result |
|-------|--------|
| Port-scan rule fired on real OPNsense log? | |
| Number of blocked ports reported | |

## Sources

- NIST SP 800-61 Rev. 3
- MITRE ATT&CK T1046 Network Service Discovery
- Wireshark display filter reference, https://www.wireshark.org/docs/dfref/
- SANS, "Building a world-class SOC" / SOC role descriptions (general reference)
