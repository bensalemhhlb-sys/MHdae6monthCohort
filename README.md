# MHdae6monthCohort — Cybersecurity Portfolio

**Mostafa Hirch** · DAE 6-month Cybersecurity Cohort (Jul–Dec 2026)
Portfolio site: [`docs/`](docs/) (GitHub Pages) · Home lab: [`Network_Lab/documents`](Network_Lab/documents) · Tools: [`tools/logsentinel`](tools/logsentinel)

Each course folder contains a `README.md` scorecard that maps every rubric criterion to its document and evidence.
Status legend: ✅ evidenced · 🟡 partial (written deliverable done, some lab evidence/screenshots pending) · ⬜ lab work still to do.

## Semester 6 courses (11/09/26 – 12/03/26)

| Course | Folder | Pts | Status |
|---|---|---|---|
| Cyber Threats and Vulnerabilities 1 | [cyber_threats_and_vulnerabilities_1](cyber_threats_and_vulnerabilities_1/) | 5 | Malware analysis (VMRay/QuasarRAT), APT10 ATT&CK mapping, Nmap assessment, risk register ✅ · SET template, OpenCTI ⬜ |
| Cybersecurity Basics 2 | [cybersecurity_basics_2](cybersecurity_basics_2/) | 5 | Policies, IRP, playbooks, SOC alerts written 🟡 · screenshots / hash verification pending |
| HTML 1 | [html_1](html_1/) | 4 | ✅ site in `html_1/site/` |
| Incident Response 1 | [incident_response_1](incident_response_1/) | 6 | Playbooks, tracker, report, RCA ✅ · Wazuh, Volatility, imaging ⬜ (see 17-step build sequence) |

## Semester 1 courses (7/01/26 – 7/16/26)

| Course | Folder | Pts | Status |
|---|---|---|---|
| Secure Software Development 1 (Python 1) | [secure_software_development_1](secure_software_development_1/) | 6 | Secure coding, 22 passing tests, code review ✅ · SonarLint/GitGuardian, DVWA tests ⬜ |
| Prompt Engineering 1 | [prompt_engineering_1](prompt_engineering_1/) | 6 | LogSentinel AI integration + hallucination corrections 🟡 · image generation, chat export ⬜ |
| Unix 2 | [unix_2](unix_2/) | 4 | Demo script ready (`unix2_demo.sh`) · run on Kali + screenshots ⬜ |
| Version Control 1 | [version_control_1](version_control_1/) | 4 | ✅ (screenshots optional) |
| Figma 1 · Logic 1 · Unix 1 | [figma_1](figma_1/) · [logic_1](logic_1/) · [unix_1](unix_1/) | — | Submitted |

## Earlier coursework

[cybersecurity_basics_1](cybersecurity_basics_1/) · [network_security_1](network_security_1/) · [network_security_2](network_security_2/) · [digital_forensics_1](digital_forensics_1/) · [ethical_hacking_1](ethical_hacking_1/) · [penetration_testing_1](penetration_testing_1/) · [design_1](design_1/) · [python_1](python_1/) · [semester_2](semester_2/) · [learning](learning/)

## Lab environment (summary)

VirtualBox on a Windows 11 host (earlier UTM on a MacBook) · Kali Linux (instructor-approved substitute for Parrot OS) · Ubuntu server · Metasploitable 2 · OPNsense firewall with LAN `192.168.10.0/24` and DMZ `192.168.20.0/24` · Wireshark/tcpdump · Nmap · LogSentinel (my Python log-triage tool with optional AI second opinion).

> Honesty note: documents distinguish executed work from planned procedures. Items marked ⬜ include exact commands and a screenshot checklist; no results have been invented.
