# Rubric 5 – IR Documentation & Reporting

[← Back to course README](README.md)

## Rubric requirement (verbatim)

> IR Documentation & Reporting: IR playbook with response procedures for common incidents, tool-specific commands, and evidence collection steps. Incident tracking system documenting incident details, response actions, and timeline. Complete incident report for 1 security event following standard formats. Documentation of all IR tools and procedures with usage.

## Status summary

| Sub-requirement | Status | Notes |
|---|---|---|
| IR playbook (common incidents, tool commands, evidence steps) | ✅ Written | Three playbooks: SSH brute force, port scan, suspicious PowerShell/malware. |
| Incident tracking system | ✅ Created with real events | [`incident_tracker.csv`](incident_tracker.csv) holds 3 real incidents (INC-2026-001…003). |
| Complete incident report (standard format) | ✅ Written from real data | INC-2026-003 (TPM/crypto degradation alert, 2026-11-23) in NIST SP 800-61 structure. Unknowns are stated. |
| Documentation of IR tools and usage | ✅ Written | Tools I have used are marked as used; tools still to deploy are marked \*. |

## Evidence from my lab (real, linked)

- **LogSentinel report history on Windows host "Haitham"**, taken from my AI-integration document:
  - 2026-11-09 18:38 UTC: rules-only run, 24 h window, 239 events, 0 critical / 1 high / 5 medium / 6 low.
  - 2026-11-09 19:20 UTC: AI run, 489 events.
  - 2026-11-14 17:28 UTC: AI run, 666 events.
  - 2026-11-23 16:27 UTC: AI run, elevated, 564 events, 0 critical / 1 high / 6 medium / 11 low. The summary was "no compromise; one High finding, 'Platform crypto/TPM subsystem degradation'".

  Source: [AI Integration in the Home Lab](../learning/_Documentation%20of%20AI%20Integration%20in%20the%20Home%20Lab.pdf)
- **Tool documentation and test results:** [LogSentinel README](../tools/logsentinel/README.md), [TEST-RESULTS.md](../tools/logsentinel/TEST-RESULTS.md) (2026-11-05, synthetic data from `make_samples.py`: 175 events → 22 findings).
- **IR plan foundation:** my 6-phase IR plan (Preparation, Identification, Containment, Eradication, Recovery, Lessons Learned within 14 days). [Cybersecurity Basics 1 Rubric 2](../cybersecurity_basics_1/Cybersecurity%20Basics%201%20Project,%20Rubric%202%20of%204.pdf)
- **Real network tool usage:** Nmap and Wireshark (Wk6), tcpdump (Wk5), OPNsense and ufw (Wk5, Wk9–11). See the R1–R3 links.

## Deliverable

### 1. IR playbooks

All three follow the same phases as my CB1 R2 plan: **Detect → Triage → Preserve → Contain → Eradicate → Recover → Lessons learned**. Containment commands are detailed in [Rubric 3](Rubric_3_Incident_Response_and_Containment.md#3-containment-playbook); evidence commands are in [Rubric 4](Rubric_4_Digital_Evidence_Management.md).

#### PB-01 SSH brute force / suspicious login

| Phase | Action | Commands (Kali analyst / Ubuntu target) |
|---|---|---|
| Detect | Wazuh 5710/5760/5712/**100100**; LogSentinel "brute force" (≥5 failures from one IP) | Dashboard filter `rule.id:(100100 OR 100101 OR 5712)` · `sudo python3 logsentinel.py --hours 24 --offline` |
| Triage | Count failures, list users tried, check for any success | `sudo grep "Failed password" /var/log/auth.log \| awk '{print $(NF-3)}' \| sort \| uniq -c \| sort -rn` · `sudo grep "Accepted" /var/log/auth.log` · `last -F -n 20` |
| Preserve | Copy logs, live state, and a pcap if still active | `sudo ./ir_live_collect.sh INC-x /mnt/evidence` · `sudo tcpdump -i any -w ssh.pcap port 22` · `sha256sum` |
| Contain | Block the source; lock any affected account | `sudo ufw insert 1 deny from <ip>` · OPNsense `IR_BLOCKLIST` · `sudo passwd -l <user>` |
| Eradicate | Remove unknown keys/users; rotate passwords | `sudo cat /home/*/.ssh/authorized_keys` · `sudo awk -F: '$3>=1000' /etc/passwd` · `sudo userdel -r <rogue>` |
| Recover | Harden sshd and restart | `/etc/ssh/sshd_config`: `PasswordAuthentication no`, `PermitRootLogin no`, `MaxAuthTries 3`; `sudo systemctl restart ssh`; optionally `sudo apt install fail2ban` |
| Escalate if | **100101** (success after failures) → SEV1 | – |

#### PB-02 Port scan / reconnaissance

| Phase | Action | Commands |
|---|---|---|
| Detect | Wazuh **100120/100122**; LogSentinel firewall blocks ≥15 ports; Wireshark SYN-only pattern (as in my Wk6 analysis) | Display filter `tcp.flags.syn == 1 && tcp.flags.ack == 0 && ip.src == <ip>` · `Statistics → Conversations` |
| Triage | Internal or external source? Authorised test? Which ports answered? | OPNsense *Firewall → Log Files → Live View* filter on source · `sudo ss -tulpn` on the target |
| Preserve | Save the capture and firewall log | `sudo tcpdump -i eth0 -w scan.pcap host <ip>` · export the OPNsense log · `sha256sum` |
| Contain | Block the source if not authorised | OPNsense alias block + kill states · `sudo ufw insert 1 deny from <ip>` |
| Eradicate / Recover | Close services that should not be exposed | `sudo systemctl disable --now vsftpd inetd` · verify with `nmap -sS -Pn <target>` from Kali |
| Note | A scan alone is usually SEV3/SEV4. Raise the severity if exploitation attempts follow (as my Wk7 vsftpd attempt would have). | – |

#### PB-03 Suspicious PowerShell / possible malware (Windows host)

| Phase | Action | Commands (Windows PowerShell, admin) |
|---|---|---|
| Detect | LogSentinel `psbad` rule (4104 with encoded content), Defender 1116/1117 | `python logsentinel.py --hours 24` (my tool) |
| Triage | Pull the script block and decode it | `Get-WinEvent -FilterHashtable @{LogName='Microsoft-Windows-PowerShell/Operational'; Id=4104} -MaxEvents 20 \| Format-List TimeCreated,Message` · `[Text.Encoding]::Unicode.GetString([Convert]::FromBase64String('<b64>'))` |
| Preserve | Export the event logs before anything else rolls them over | `wevtutil epl Microsoft-Windows-PowerShell/Operational C:\IR\ps_oper.evtx` · `wevtutil epl Security C:\IR\security.evtx` · `Get-FileHash C:\IR\*.evtx -Algorithm SHA256` |
| Scope | Processes, network, persistence | `Get-Process \| Sort StartTime -Desc \| Select -First 30 Name,Id,StartTime,Path` · `Get-NetTCPConnection -State Established` · `Get-ScheduledTask \| ? State -ne Disabled` · `Get-CimInstance Win32_StartupCommand` |
| Contain | Disconnect the host network; pause the lab VMs | `Disable-NetAdapter -Name "Wi-Fi" -Confirm:$false` · `VBoxManage controlvm "<VM>" pause` |
| Eradicate | Full Defender scan; remove the persistence found | `Start-MpScan -ScanType FullScan` · `Get-MpThreatDetection` |
| Recover / Lessons | Re-enable the network; monitor 4104 for 7 days | Add Sysmon (process creation with parent) to the Phase 1 roadmap |

### 2. Incident tracking system

File: [`incident_tracker.csv`](incident_tracker.csv). It opens in Excel, LibreOffice or GitHub's CSV viewer. The columns are: ID, date opened, source, category, severity, status, owner, response actions, timeline notes, date closed and evidence reference. Only real events are entered:

| ID | Opened | Category | Severity | Status | Closed |
|---|---|---|---|---|---|
| INC-2026-001 | 2026-09-23 | Recon – Nmap SYN scan of Ubuntu 192.168.78.5 (my authorised lab test) | SEV4 (SEV3 if source unknown) | Closed – authorised test | 2026-09-23 |
| INC-2026-002 | 2026-11-09 | Execution – encoded PowerShell 4104 (LogSentinel HIGH) | SEV2 at detection | **Open – pending verification** (decoded content not preserved) | – |
| INC-2026-003 | 2026-11-23 | System integrity – TPM/crypto degradation (LogSentinel HIGH, "AI – verify") | SEV4 after triage | Closed – benign | 2026-11-23 |

Workflow: open a row at detection → update *status* and *response actions* at each phase → link evidence item numbers (custody form, R4) → close with the date and the lessons-learned reference.

### 3. Incident report – INC-2026-003 (NIST SP 800-61 format)

| Field | Content |
|---|---|
| **Incident ID** | INC-2026-003 |
| **Title** | Platform crypto / TPM subsystem degradation alert on the lab host |
| **Reporter / handler** | Mostafa Hirch (owner of the lab and of LogSentinel) |
| **Detection date** | 2026-11-23. The report was generated at 16:27 UTC and covered the previous 24 h. |
| **Affected asset** | Windows 11 laptop "Haitham", the VirtualBox host running the entire home lab |
| **Detection source** | LogSentinel v1.0, AI-assisted run (Nemotron 3 Ultra via OpenRouter, public IPs and emails redacted), elevated privileges, 564 events |
| **Report totals** | 0 critical, 1 high, 6 medium, 11 low |
| **Final classification** | Not a security incident: a platform-health event (benign true positive). **SEV4.** |
| **Status** | Closed |

**1. Summary.** My log-triage tool raised one HIGH finding: "Platform crypto/TPM subsystem degradation". The tool tagged it *AI – verify*. It was based on BitLocker EventID 24641 and Microsoft-Windows-Crypto-NCrypt EventID 1. The AI summary also linked a BitLocker master-key error and a Secure Boot update failure. The summary concluded "no compromise". I reviewed it and judged the activity non-malicious.

**2. Detection and analysis.**

- *Indicators.* There was a cluster of TPM/crypto-provider errors plus a BitLocker key-protector error. Because these touch disk encryption and boot integrity, the rules engine rated them HIGH.
- *Why it could have been malicious.* Tampering with TPM or BitLocker can come before disk-encryption bypass or a boot-level persistence attempt.
- *Why it was judged benign.*
  1. No accompanying high-severity security indicators in the same run. There were 0 critical findings, and this was the only HIGH, so neither the critical log-clearing rule (1102/104) nor the high new-user rule fired. The 6 medium and 11 low findings are not itemised in the repo.
  2. The same family of platform errors (Secure Boot SBAT failure, BitLocker key error) had already shown up in earlier runs on 2026-11-09 and 2026-11-14. That fits an ongoing firmware/OS update problem, not a single event.
  3. The AI review explicitly stated no compromise. I treated that as an opinion to verify, not as a verdict.
- *False positives noted in the same report.* Recurring PushNotification, LiveId and AppX warnings were classified as normal Windows noise that the rules over-reported.

**3. Containment, eradication and recovery.** No containment was required. Remediation and verification checks:

```powershell
tpm.msc                       # TPM status: "The TPM is ready for use"
manage-bde -status            # BitLocker protection status and key protectors per volume
Get-Tpm                       # TpmPresent / TpmReady / TpmEnabled
Confirm-SecureBootUEFI        # Secure Boot state
```

**4. Timeline (UTC).**

| Time | Event |
|---|---|
| 2026-11-09 | Earlier runs already show Secure Boot SBAT failure and VSS aborts (AI run, 489 events). |
| 2026-11-14 17:28 | Run shows a BitLocker key error, a WMI 5858 burst and an Npcap service failure (666 events). |
| 2026-11-22 16:27 → 2026-11-23 16:27 | Collection window of the reporting run. |
| 2026-11-23 16:27 | Report generated. HIGH: TPM/crypto degradation (AI – verify). |
| 2026-11-23 | Analyst review: judged non-malicious; incident closed as benign (SEV4). |

**5. What is *not* known.** The report contains real host logs and is kept outside the repository, so:

- the exact event timestamps and counts of 24641 and NCrypt EventID 1 are not reproduced here;
- the outputs of `tpm.msc` and `manage-bde -status` were not saved as evidence;
- the root cause (for example a pending firmware/TPM update or a Windows servicing issue) has not been confirmed.

**6. Impact.** No confirmed confidentiality or integrity impact. The availability risk is that the BitLocker recovery key could be requested at boot if the TPM state changes. Mitigation: confirm the recovery key is backed up (Microsoft account or printed).

**7. Lessons learned and follow-up.**

| # | Lesson / action | Owner | Due |
|---|---|---|---|
| 1 | Save remediation-command output (screenshots + `Get-FileHash`) with every closed incident. | Me | next incident |
| 2 | Add a LogSentinel allow-list for known-benign Windows noise (PushNotification, LiveId, AppX) to cut alert fatigue. | Me | – |
| 3 | Treat "AI – verify" findings as hypotheses: the closing evidence must be a command result, not the AI text. | Me | standing |
| 4 | Check for and install firmware/TPM updates from the laptop vendor; re-run LogSentinel and compare. | Me | – |

### 4. IR tool documentation

| Tool | Purpose in IR | Key usage (this lab) | Status |
|---|---|---|---|
| **Wireshark** | Packet analysis, protocol reconstruction | Capture filter `host 192.168.78.5`; display `tcp.flags.syn==1 && tcp.flags.ack==0`; *Follow TCP Stream*; *Export Specified Packets* | ✅ used Wk5–6, Wk11 |
| **tcpdump** | Headless capture for evidence | `sudo tcpdump -i any -A 'tcp port 23' -w telnet-capture.pcap` | ✅ used Wk5 |
| **Nmap** | Exposure check / containment verification | `sudo nmap -sS -sV -Pn <ip>`; `nmap -p- -sV` | ✅ used Wk3–6, Nov 9 |
| **OPNsense** | Segmentation, blocking, firewall logs | Aliases plus block rules; *Firewall → Log Files*; *Diagnostics → States*; *System → Configuration → Backups* | ✅ used Wk8–11 |
| **ufw** | Host firewall containment | `sudo ufw insert 1 deny from <ip>`; `sudo ufw status numbered`; `sudo ufw default deny incoming` | ✅ used Wk5, Wk10 |
| **ss / ps / journalctl** | Live response | `sudo ss -tulpn`; `ps auxf`; `journalctl -u ssh` | ✅ `ss`, `ufw status` used Wk5 |
| **LogSentinel** (own tool) | Lightweight SIEM-style triage, multi-source correlation | `python logsentinel.py --hours 24 [--offline]`; reads Windows logs, journald/auth.log, macOS unified log, Wazuh alerts.json, filterlog, Suricata | ✅ used on the Windows host; ⬜ untested on VMs and macOS |
| **ir_live_collect.sh** | Volatile data collection + hashing | `sudo ./ir_live_collect.sh <INC> /mnt/evidence` | Written; ⬜ not yet run |
| **VBoxManage** | Snapshot, isolation, memory/disk acquisition | `snapshot take --live`, `controlvm setlinkstate1 off`, `debugvm dumpvmcore`, `clonemedium` | ⬜ IR use to practise |
| **Wazuh**\* | SIEM: agents, rules, dashboard | Custom rules in [`wazuh/local_rules.xml`](wazuh/local_rules.xml) | \* to deploy (R1) |
| **Volatility 3**\* | Memory analysis | `vol -f mem.lime linux.pslist / linux.bash / linux.sockstat` | \* to deploy |
| **LiME**\* | Linux memory acquisition | `insmod lime-$(uname -r).ko "path=... format=lime"` | \* module build failed before (headers), fix known |
| **dd / dc3dd / dcfldd**\* | Disk imaging with hashing | `dc3dd if=/dev/sdb hof=img.dd hash=sha256 log=img.log` | \* to practise |
| **sha256sum / Get-FileHash** | Evidence integrity | `sha256sum file > file.sha256` | used in docs; ⬜ no recorded evidence hashes yet |

## To complete in the lab

| Step | Action | Screenshot |
|---|---|---|
| 1 | Run PB-01 end-to-end during the R2 SSH test and add it to the tracker as INC-2026-004 | `[ ] R5_pb01_run.png` |
| 2 | Decode and record the 2026-11-09 4104 script block (if the event is still in the PowerShell log), then close or escalate INC-2026-002 | `[ ] R5_inc002_decoded.png` |
| 3 | Save `tpm.msc` / `manage-bde -status` output for INC-2026-003 | `[ ] R5_inc003_tpm_status.png` |
| 4 | Screenshot of the tracker opened in a spreadsheet | `[ ] R5_incident_tracker.png` |

## Sources

- [AI Integration in the Home Lab (report history)](../learning/_Documentation%20of%20AI%20Integration%20in%20the%20Home%20Lab.pdf)
- [LogSentinel README](../tools/logsentinel/README.md), [TEST-RESULTS.md](../tools/logsentinel/TEST-RESULTS.md)
- [Cybersecurity Basics 1 Rubric 2 – IR plan](../cybersecurity_basics_1/Cybersecurity%20Basics%201%20Project,%20Rubric%202%20of%204.pdf)
- [NetSec1 IR diagram](../Claude%20outputs/NetSec1_Incident_Response_Diagram.svg)
- NIST SP 800-61r2 (incident handling); Microsoft docs (PowerShell script block logging, BitLocker `manage-bde`).
