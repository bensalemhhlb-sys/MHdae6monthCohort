# Rubric 1: Identify and Analyze Cyber Threats

## Rubric requirement (verbatim)

> Identify and Analyze Cyber Threats: analysis of a malware sample using VirusTotal or Any.Run/Hybrid Analysis, documenting detection results, behavioral indicators, and potential impact; creation of 1 phishing template using Social Engineering Toolkit (SET) in Parrot OS/Kali Linux; mapping of 1 real APT campaign to MITRE ATT&CK.

## Status summary

| Sub-requirement | Status | Notes |
|-----------------|--------|-------|
| Malware sample analysis (detection results, behavioural indicators, impact) | ✅ | QuasarRAT sample, VMRay dynamic analysis report #32554818 (VMRay is one of the sandboxes shown in VirusTotal's Behavior tab) |
| AV detection ratio from the VirusTotal Detection tab | 🟡 | Optional screenshot still to add |
| 1 phishing template with SET (Kali, instructor-approved instead of Parrot OS) | ⬜ | Lab-only plan and awareness write-up ready; not built yet |
| 1 real APT campaign mapped to MITRE ATT&CK | ✅ | APT10 / menuPass, Operation Cloud Hopper (QuasarRAT is one of its tools), cross-referenced with the sample's behaviour; Navigator screenshot optional |

## Evidence from my lab (real, linked)

- Malware sandbox report: [evidence/VMRay_QuasarRAT_Dynamic_Analysis_Report_32554818.pdf](evidence/VMRay_QuasarRAT_Dynamic_Analysis_Report_32554818.pdf). I looked up the sample on VirusTotal; this PDF is the VMRay dynamic analysis report available through VirusTotal's Behavior tab. I did not run the sample myself; the sandbox did.
- Kali Linux VM (192.168.10.10 on the OPNsense LAN, Wk8-11), where SET will run: [Week 9 Day 4](../Network_Lab/documents/home%20lab%203-month%20project%20week%209/Home%20Lab%20Project%20Week%209,%20Day%204.pdf)
- Related detection rules in my own tool (`avoff` for Defender EventIDs 5001/5010/5012, `psbad` for EventID 4104): [logsentinel.py](../tools/logsentinel/logsentinel.py)

## Deliverable

### A. Malware sample analysis: QuasarRAT (VMRay report #32554818)

IoCs below are defanged (`[.]`, `hxxp`). The configuration key/salt values in the report are intentionally not copied here.

#### A.1 Sample and analysis details

| Field | Value |
|-------|-------|
| Analysis / sample ID | #32554818 / #16670545 |
| Report created | 2026-08-26 17:12 UTC, run of about 6 minutes |
| Environment | Windows 10 64-bit, 73 monitored processes |
| File name / type / size | file.exe, Windows EXE x86-32, 413 KB |
| MD5 | b0aa5b2850e7ccb9d79fb2d3ec351a9f |
| SHA1 | 4e4a0dffc782a9fbece9de231413800495cca3ac |
| SHA256 | a63cffc78eea1c004b2e56ef5ae6573662376b5c6ec8ebbaef27cac7344fc743 |
| ImpHash | f34d5f2d4577ed6d9ceec516c1f5a744 |

#### A.2 Detection results

| Item | Result |
|------|--------|
| Verdict | **MALICIOUS**, classification **Backdoor** |
| Threat names | Mal/Generic-S, Mal/HTMLGen-A, QuasarRAT, xRAT |
| VMRay threat identifiers | 31 rules, 120 matches |
| YARA | "QuasarRAT" and "xRAT_1" (ruleset RATs) matched in the sample file and in memory dumps (score 4/5) |
| Extracted configuration | QuasarRAT version 3.1.5, C2 `c2[.]ethanremote[.]co[.]uk:443` TCP |
| Reputation | C2 domain labelled Mal/HTMLGen-A; resolved IP 185.198.58[.]107 marked MALICIOUS |
| AV engine ratio (VirusTotal Detection tab) | Not captured yet (optional screenshot) |

#### A.3 Behavioural indicators

| Behaviour | Detail from the report | Score |
|-----------|------------------------|-------|
| Defence evasion: Defender exclusion | file.exe starts a hidden powershell.exe that adds a Windows Defender exclusion | 4/5 |
| Defence evasion: blocks security sites | hosts file modified so 62 AV/security domains (e.g. virustotal.com, kaspersky.com, malwarebytes.com) resolve to 127.0.0.1 | |
| Defence evasion: Mark-of-the-Web removed | Zone.Identifier deleted from file.exe and Client.exe | 3/5 |
| Process injection | client.exe injects into iexplore.exe | 3/5 |
| Keylogging | client.exe installs a system-wide WH_KEYBOARD_LL hook | 3/5 |
| Discovery | WMI queries Win32_OperatingSystem, Win32_BIOS, Win32_BaseBoard, Win32_Processor; external IP check `hxxp://ip-api[.]com/json/` (208.95.112[.]1, YARA IP_Fingerprinting) | |
| Persistence | Hidden copy at `C:\Users\<sandbox user>\AppData\Roaming\SubDir\Client.exe`; scheduled task at logon (via COM); Run-key entry | |
| Privilege | Enables SeDebugPrivilege | |
| Single-instance marker | Mutex `$Sxr-qQ88NOzcxUD13luvXs` | |
| Obfuscation | About 49-50 APIs resolved dynamically | |
| Side effect | svchost.exe crashed during the run (results may be incomplete) | |
| Network | DNS to the C2 domain, outbound TCP 443 to 185.198.58[.]107, HTTP to ip-api[.]com; ports 53/80/443; about 64.47 KB sent | |

#### A.4 ATT&CK techniques reported by VMRay (with current IDs)

| VMRay ID | Technique | Current ATT&CK ID |
|----------|-----------|-------------------|
| T1059 | Command and Scripting Interpreter | T1059 (T1059.001 PowerShell) |
| T1047 | Windows Management Instrumentation | T1047 |
| T1053 | Scheduled Task/Job | T1053.005 |
| T1060 | Registry Run Keys / Startup Folder | **T1547.001** |
| T1179 | Hooking | **T1056.004** (Credential API Hooking) |
| T1055 | Process Injection | T1055 |
| T1089 | Disabling Security Tools | **T1562.001** |
| T1096 | NTFS File Attributes | **T1564.004** |
| T1036 | Masquerading | T1036 |
| T1143 | Hidden Window | **T1564.003** |
| T1045 | Software Packing | **T1027.002** |
| T1112 | Modify Registry | T1112 |
| T1134 | Access Token Manipulation | T1134 |
| T1056 | Input Capture | T1056 (T1056.001 Keylogging) |
| T1082 | System Information Discovery | T1082 |
| T1012 | Query Registry | T1012 |
| T1016 | System Network Configuration Discovery | T1016 |
| T1124 | System Time Discovery | T1124 |
| T1485 | Data Destruction | T1485 |
| T1486 | Data Encrypted for Impact | T1486 |

Note: T1485/T1486 are VMRay heuristics; QuasarRAT is a remote-access tool, not ransomware, so I treat these as low-confidence.

#### A.5 Potential impact

| Area | Impact |
|------|--------|
| Confidentiality | Full remote access, keystroke logging and credential theft |
| Integrity | Attacker can run commands, change files and registry, add persistence |
| Availability / defence | AV is blinded (Defender exclusion, AV sites blocked in hosts file), so the infection can survive cleanup attempts; later payloads can be installed |
| Organisation | A single infected workstation gives an attacker a foothold for lateral movement and data theft |

#### A.6 Detection and response recommendations

1. Block `c2[.]ethanremote[.]co[.]uk` and 185.198.58[.]107 at DNS and the firewall (OPNsense), and log hits.
2. Hunt for the SHA256/MD5/ImpHash, the mutex, `AppData\Roaming\SubDir\Client.exe`, the Run key and the logon scheduled task.
3. Alert on hosts-file changes and on Defender configuration changes (EventID 5007); LogSentinel's `avoff` rule (5001/5010/5012) and `psbad` (4104 hidden/encoded PowerShell) cover related behaviour.
4. If found: isolate the host, collect memory and disk evidence, rebuild, reset all credentials typed on it.

### B. APT campaign mapping: APT10 / menuPass, Operation Cloud Hopper

- Group: menuPass / APT10 (MITRE **G0045**). QuasarRAT is MITRE software **S0262** and is listed among the tools used by menuPass.
- Campaign: Operation Cloud Hopper (2016-2017, reported by PwC UK and BAE Systems), which compromised managed IT service providers (MSPs) to reach their customers.
- I do **not** attribute the analysed sample to APT10; QuasarRAT is open source and used by many actors. The cross-reference only shows which campaign techniques the sample also exhibits.

| Tactic | Technique ID | Technique | Cloud Hopper activity (public reporting) | Seen in my sample? |
|--------|--------------|-----------|------------------------------------------|--------------------|
| Initial Access | T1566.001 | Spearphishing Attachment | Phishing emails with malicious attachments | No (sample only) |
| Initial Access | T1199 | Trusted Relationship | Access to customers through compromised MSP networks | No |
| Initial Access / Persistence | T1078 | Valid Accounts | Stolen MSP administrator credentials | No |
| Execution | T1059.003 / T1059.001 | Command shell / PowerShell | Batch scripts and command-line tooling | Yes (PowerShell) |
| Execution | T1047 | Windows Management Instrumentation | Remote execution | Yes (WMI discovery) |
| Persistence | T1053.005 | Scheduled Task | Scheduled tasks for tools | Yes |
| Persistence | T1547.001 | Registry Run Keys | Malware autostart | Yes |
| Defense Evasion | T1574.002 | DLL Side-Loading | Loaders such as PlugX/RedLeaves side-loaded via legitimate executables | No |
| Defense Evasion | T1036 | Masquerading | Tools named like legitimate files | Yes |
| Credential Access | T1003 | OS Credential Dumping | Mimikatz-style credential theft | Partially (keylogging, T1056.001) |
| Discovery | T1016 / T1082 | Network and system discovery | Network reconnaissance inside victims | Yes |
| Lateral Movement | T1021.001 | Remote Desktop Protocol | Movement between MSP and customer hosts | No |
| Command and Control | T1071 / T1090 | Application layer protocol / proxies | RATs (QuasarRAT, RedLeaves, ChChes, PlugX) via proxied C2 | Yes (TLS/443 C2) |
| Collection | T1560.001 | Archive via Utility | Data staged in compressed archives | No |
| Exfiltration | T1041 | Exfiltration Over C2 Channel | Data sent out over C2 | Possible (64 KB sent, content unknown) |

**Defensive lessons for my lab**

1. Egress control works against RATs: my OPNsense DMZ default-deny outbound policy (Wk10 Day 3) limits C2 channels.
2. Trusted-relationship attacks mean admin workstations (my Kali admin host) need the strongest protection.
3. Watch for defence-tampering events (Defender exclusions, hosts-file edits), which this sample used first.

### C. Phishing template (awareness exercise)

Scope and rules:

- Built only with the Social-Engineer Toolkit on my Kali VM, inside the isolated OPNsense lab network, with instructor approval.
- Never sent to any real person or mailbox; used only to study what a phishing page looks like.
- No real brand, logo or organisation imitated; a fictional "Lab Portal" only.

| Red flag a user should notice | Present in my template? |
|-------------------------------|-------------------------|
| Sender / URL does not match the claimed organisation | |
| Urgency or threat ("account locked in 24 h") | |
| Request for credentials | |
| Plain HTTP or an IP address instead of a known domain | |
| Generic greeting | |

How a defender catches it: user reporting, mail-gateway URL reputation, web-proxy logs, LogSentinel web-log rules.

## To complete in the lab

1. (Optional) VirusTotal Detection tab for SHA256 `a63cffc78eea1c004b2e56ef5ae6573662376b5c6ec8ebbaef27cac7344fc743` (lookup only, no download), to show the AV detection ratio. `[ ] Screenshot: R1_virustotal_detection.png` and record the ratio: ______
2. (Optional) ATT&CK Navigator layer for G0045 with the techniques above highlighted. `[ ] Screenshot: R1_attack_navigator_G0045.png`
3. SET template on Kali 192.168.10.10 (isolated network, instructor-approved): start `sudo setoolkit`, follow the official SET documentation for a web template using a fictional site, view it only from another lab VM, then shut it down.
   - `[ ] Screenshot: R1_set_menu.png` · `[ ] Screenshot: R1_template_in_lab_browser.png`
   - Fill the red-flag table in section C.

## Sources

- VMRay dynamic analysis report #32554818 (in [evidence/](evidence/VMRay_QuasarRAT_Dynamic_Analysis_Report_32554818.pdf))
- MITRE ATT&CK: QuasarRAT S0262, https://attack.mitre.org/software/S0262/ ; menuPass G0045, https://attack.mitre.org/groups/G0045/
- PwC UK and BAE Systems, "Operation Cloud Hopper" (2017)
- US DOJ indictment of APT10 members (December 2018)
- Social-Engineer Toolkit, https://github.com/trustedsec/social-engineer-toolkit
