# Home Lab Security Knowledge Base

A categorised index of my own lab documentation and the official references I use. Internal links point to real documents in this repository; external links point to official sources. Maintained by the lab owner; reviewed at the end of each course.

How to use: find the category, open the internal doc for "how I did it in my lab", then the external reference for the authoritative detail.

## 1. Lab Build

| Resource | Type | What it covers |
|----------|------|----------------|
| [Week 3 Day 1: VirtualBox 7.2.20 + Extension Pack](../../Network_Lab/documents/home%20lab%203-month%20project%20week%203/Home%20Lab%20Project%20Week%203,%20Day%201.pdf) | Internal | Hypervisor installation on the Windows host |
| [Week 4 Day 1: baseline mapping and VM baselines](../../Network_Lab/documents/home%20lab%203-month%20project%20week%204/home%20lab%20project%20week%204%20day%20%201.pdf) | Internal | `nmap -sn`, NAT limitation, saved baselines |
| [Week 8 Day 1: OPNsense download and install](../../Network_Lab/documents/home%20lab%203-month%20project%20week%208/Home%20Lab%20Project%20Week%208,%20Day%201.pdf) | Internal | Firewall VM build |
| [Week 12 Day 1: backups and exports](../../Network_Lab/documents/home%20lab%203-month%20project%20week%2012/Home%20Lab%20Project%20Week%2012,%20Day%201.pdf) | Internal | OPNsense XML backup, OVA export checklist |
| [VirtualBox User Manual](https://www.virtualbox.org/manual/) | External | Networking modes, snapshots |
| [Kali Linux documentation](https://www.kali.org/docs/) | External | Install, image verification |

## 2. Network Security

| Resource | Type | What it covers |
|----------|------|----------------|
| [Week 9 Day 4: aliases and LAN rules](../../Network_Lab/documents/home%20lab%203-month%20project%20week%209/Home%20Lab%20Project%20Week%209,%20Day%204.pdf) | Internal | KALI_ADMIN / UBUNTU_SRV least-privilege rules |
| [Week 10 Day 1: host firewall layer](../../Network_Lab/documents/home%20lab%203-month%20project%20week%2010/Home%20Lab%20Project%20Week%2010,%20Day%201%20new.pdf) | Internal | ufw default deny, `nc -zv` tests |
| [Week 10 Day 3: DMZ egress rules](../../Network_Lab/documents/home%20lab%203-month%20project%20week%2010/Home%20Lab%20Project%20Week%2010,%20Day%203.pdf) | Internal | Default-deny outbound |
| [Week 11 Day 1: before/after firewall scans](../../Network_Lab/documents/home%20lab%203-month%20project%20week%2011/Home%20Lab%20Project%20Week%2011,%20Day%201.pdf) | Internal | Verification with Wireshark |
| [Real Nmap scan of Metasploitable2](../../nmap-scan.rtf) | Internal | Full-port version scan |
| [CTV1 Rubric 2: vulnerability classification](../../cyber_threats_and_vulnerabilities_1/Rubric_2_Vulnerability_Assessment.md) | Internal | Findings, CVEs, network map |
| [OPNsense documentation](https://docs.opnsense.org/) | External | Rules, aliases, backups |
| [Nmap Reference Guide](https://nmap.org/book/man.html) | External | Scan options |

## 3. Incident Response and Forensics

| Resource | Type | What it covers |
|----------|------|----------------|
| [Rubric 2: IR plan, chain of custody, triage](../Rubric_2_Incident_Response.md) | Internal | 5-step IRP for the lab |
| [Rubric 5: playbooks and incident reporting](../Rubric_5_Security_Documentation.md) | Internal | SSH brute force, port scan, PowerShell playbooks |
| [Week 5 Day 4: cleartext credential capture](../../Network_Lab/documents/home%20lab%203-month%20project%20week%205/Home%20Lab%20Project%20Week%205,%20Day%204.pdf) | Internal | tcpdump/Wireshark evidence collection |
| [Week 6 Day 2: scan capture analysis](../../Network_Lab/documents/home%20lab%203-month%20project%20week%206/Home%20Lab%20Project%20Week%206,%20Day%202.pdf) | Internal | Defender view of a SYN scan |
| [IR diagram](../../Claude%20outputs/NetSec1_Incident_Response_Diagram.svg) | Internal | Contain / Remove / Recover / Review |
| [NIST SP 800-61 Rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final) | External | Incident response recommendations |
| [NIST SP 800-86](https://csrc.nist.gov/pubs/sp/800/86/final) | External | Forensics in incident response |
| [MITRE ATT&CK](https://attack.mitre.org/) | External | Adversary techniques |

## 4. Tools

| Resource | Type | What it covers |
|----------|------|----------------|
| [LogSentinel README](../../tools/logsentinel/README.md) | Internal | My log-triage tool: sources, rules, AI option |
| [LogSentinel test results](../../tools/logsentinel/TEST-RESULTS.md) | Internal | Synthetic-data test, bugs fixed |
| [AI integration in the home lab](../../learning/_Documentation%20of%20AI%20Integration%20in%20the%20Home%20Lab.pdf) | Internal | LLM integration, report history, lessons |
| [Wireshark User's Guide](https://www.wireshark.org/docs/wsug_html_chunked/) | External | Capture and display filters |
| [Wireshark display filter reference](https://www.wireshark.org/docs/dfref/) | External | Filter fields |
| [tcpdump man page](https://www.tcpdump.org/manpages/tcpdump.1.html) | External | Command-line capture |

## Maintenance

| Date | Change | By |
|------|--------|----|
| 2026-12-02 | Knowledge base created with 4 categories | Lab owner |
