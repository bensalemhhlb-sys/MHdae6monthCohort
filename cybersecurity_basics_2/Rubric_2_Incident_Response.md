# Rubric 2: Implement Incident Response and Handling

## Rubric requirement (verbatim)

> Implement Incident Response and Handling: IRP with 5-step framework (preparation, identification, containment, eradication, recovery); at least 1 forensic tool used for data collection; at least 2 forms of evidence with chain of custody documentation; triage of 3 incident types by severity and business impact; post-incident summary with at least 2 lessons learned.

## Status summary

| Sub-requirement | Status | Notes |
|-----------------|--------|-------|
| IRP with the 5 steps | ✅ | Section A, expanded from my CB1 Rubric 2 plan |
| >= 1 forensic tool for data collection | ✅ | Wireshark and tcpdump captures (Wk5 Day 4, Wk6 Day 2) |
| >= 2 forms of evidence with chain of custody | 🟡 | Evidence identified (pcapng + LogSentinel report); form ready, hashes blank until computed |
| Triage of 3 incident types | ✅ | Section D |
| Post-incident summary with >= 2 lessons | ✅ | Section E, real 4104 and TPM alerts |

## Evidence from my lab (real, linked)

- Base IR plan and policy: [Cybersecurity Basics 1 Rubric 2](../cybersecurity_basics_1/Cybersecurity%20Basics%201%20Project,%20Rubric%202%20of%204.pdf)
- tcpdump and Wireshark collection of cleartext logins (`sudo tcpdump -i any -A 'tcp port 23' -w telnet-capture.pcap`, filters `tcp.port==23/21/80`, Export Specified Packets): [Week 5 Day 4](../Network_Lab/documents/home%20lab%203-month%20project%20week%205/Home%20Lab%20Project%20Week%205,%20Day%204.pdf)
- Scan capture `week6-day2-nmap-scan.pcapng` (capture filter `host 192.168.78.5`): [Week 6 Day 2](../Network_Lab/documents/home%20lab%203-month%20project%20week%206/Home%20Lab%20Project%20Week%206,%20Day%202.pdf). The pcapng files are not in the repo.
- LogSentinel real-host alerts (2026-11-09 PowerShell 4104 HIGH; 2026-11-23 TPM HIGH): report history in my [AI integration document](../learning/_Documentation%20of%20AI%20Integration%20in%20the%20Home%20Lab.pdf)
- IR flow diagram: [NetSec1_Incident_Response_Diagram.svg](../Claude%20outputs/NetSec1_Incident_Response_Diagram.svg)

## Deliverable

### A. Incident Response Plan (home lab)

Scope: Kali 192.168.10.10, Ubuntu 192.168.20.10, OPNsense, and the Windows 11 host "Haitham". Incident handler: me.

| Step | Lab actions |
|------|-------------|
| **1. Preparation** | Keep OPNsense XML backup and VM baselines/OVA exports (Wk12 Day 1 checklist); logging enabled on all block rules; Wireshark/tcpdump installed on Kali; LogSentinel copied to each host; evidence folder and chain-of-custody form ready; contact list (instructor) |
| **2. Identification** | Sources: LogSentinel severity high/critical, OPNsense logged blocks, Wireshark anomalies. Confirm by reading the raw log lines; classify with the triage matrix (section D); open an incident record with time, asset, source |
| **3. Containment** | Short term: OPNsense block rule for the source IP, or disconnect the VM's adapter in VirtualBox; take a VM snapshot before changes to preserve state. Long term: tighten aliases/ports, lock compromised accounts (`sudo passwd -l`) |
| **4. Eradication** | Remove the cause: unwanted users (`sudo deluser`), cron jobs, `/tmp` binaries, vulnerable services (e.g. purge vsftpd 2.3.4); patch (Rubric 5 guide); rotate credentials |
| **5. Recovery** | Restore from known-good baseline if integrity is doubtful; re-enable services one at a time; verify with `nmap -sV` and a fresh LogSentinel run; monitor for 7 days |
| Post-incident (from CB1) | Lessons learned review within 14 days; update rules and this plan |

### B. Forensic tool used for data collection

| Tool | What I collected (real) | Forensic value |
|------|-------------------------|----------------|
| tcpdump | `sudo tcpdump -i any -A 'tcp port 23' -w telnet-capture.pcap` (Wk5 Day 4) | Raw packets, shows cleartext credentials |
| Wireshark | `week6-day2-nmap-scan.pcapng` with capture filter `host 192.168.78.5` (Wk6 Day 2) | Full scan traffic from 192.168.78.3; Conversations statistics |
| LogSentinel | HTML reports from host "Haitham" (2026-11-09, 2026-11-23) | Normalised event timeline and findings |

Collection good practice: capture to a new file, never edit the original, export filtered copies with Export Specified Packets, hash immediately.

### C. Evidence and chain of custody

Evidence items:

| ID | Evidence | Form | Location (not in repo) |
|----|----------|------|------------------------|
| E-01 | `week6-day2-nmap-scan.pcapng` | Network capture | Kali VM |
| E-02 | LogSentinel report 2026-11-09 (4104 HIGH) | Log analysis report (HTML) | Host "Haitham" |
| E-03 (optional) | LogSentinel report 2026-11-23 (TPM HIGH) | Log analysis report (HTML) | Host "Haitham" |

Chain-of-custody form (hashes to be computed, not invented):

| Evidence ID | Description | Collected by | Date/time collected | SHA-256 at collection | Storage location | Transferred to / date | SHA-256 verified on transfer | Signature |
|-------------|-------------|--------------|---------------------|-----------------------|------------------|-----------------------|------------------------------|-----------|
| E-01 | Wk6 Nmap scan capture | Mostafa Hirch | | | | | | |
| E-02 | LogSentinel report 2026-11-09 | Mostafa Hirch | | | | | | |
| E-03 | LogSentinel report 2026-11-23 | Mostafa Hirch | | | | | | |

Hash commands:
```bash
sha256sum week6-day2-nmap-scan.pcapng | tee week6-day2-nmap-scan.pcapng.sha256
```
```powershell
Get-FileHash .\logsentinel-Haitham-*.html -Algorithm SHA256 | Format-List
```

### D. Triage of 3 incident types

| Incident type | Example from my lab | Severity | Business impact | Priority / first action |
|---------------|--------------------|----------|-----------------|-------------------------|
| Port scan / reconnaissance | Wk6 SYN scan of ~1,000 ports from one source | Medium (High if external or followed by exploitation) | Low direct impact; signals a coming attack | P3: confirm if authorised; block source; watch for follow-up |
| SSH brute force | LogSentinel rule: >= 5 failures from one IP (tested on synthetic data) | High; **Critical** if followed by a successful login | High: account takeover of a DMZ server | P2 (P1 if success): block IP, check for success, lock account |
| Suspicious encoded PowerShell (4104) | Real 2026-11-09 alert on "Haitham" | High until decoded | Potentially critical: the host runs every lab VM | P2: decode script, identify parent process; isolate host if malicious |

### E. Post-incident summary (real alerts)

| Item | 2026-11-09 PowerShell 4104 | 2026-11-23 TPM / BitLocker |
|------|----------------------------|-----------------------------|
| Detection | LogSentinel rules-only run, 239 events, 1 HIGH | LogSentinel AI run, 564 events, 0 critical / 1 high / 6 medium / 11 low |
| Finding | "Suspicious PowerShell script block" (EventID 4104, Base64) | "Platform crypto/TPM subsystem degradation (AI - verify)" from BitLocker EventID 24641 and Crypto-NCrypt EventID 1 |
| Assessment | AI review: not a confirmed compromise | Judged non-malicious, a platform health issue |
| Recommended remediation | Decode and identify the script source | Check `tpm.msc` and `manage-bde -status` |
| Status | Open until the script block is decoded | Health follow-up pending |

Lessons learned:

1. **Context before escalation.** Base64 PowerShell and TPM errors both looked serious, but neither had corroborating signs (no new users, no log clearing, no brute force). Correlation prevents false escalation.
2. **Treat AI output as a lead.** LogSentinel labels AI findings "AI - verify"; the final verdict must rest on primary evidence (decoded script, TPM status), which I still need to record.
3. **Tune for noise.** The 2026-11-23 AI review marked PushNotification, LiveId and AppX warnings as normal Windows noise that the rules over-reported; these should be down-weighted.
4. **Hash evidence immediately.** My pcaps and reports were saved but not hashed; the chain-of-custody form now makes this a required step.

## To complete in the lab

- [ ] Compute SHA-256 for E-01, E-02 (E-03 optional) and fill the form. Screenshot: R2_evidence_hashes.png
- [ ] Decode the 4104 script block and record the verdict
- [ ] Run `manage-bde -status` (admin PowerShell) and open `tpm.msc`. Screenshot: R2_tpm_status.png
- [ ] Screenshot: R2_wireshark_conversations.png from week6-day2-nmap-scan.pcapng

## Sources

- NIST SP 800-61 Rev. 3 (2025), Incident Response Recommendations and Considerations
- NIST SP 800-86, Guide to Integrating Forensic Techniques into Incident Response
- Wireshark User's Guide, https://www.wireshark.org/docs/wsug_html_chunked/
