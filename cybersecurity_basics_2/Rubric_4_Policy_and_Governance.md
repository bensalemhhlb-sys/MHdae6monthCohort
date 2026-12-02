# Rubric 4: Develop and Implement Security Policies and Governance

## Rubric requirement (verbatim)

> Develop and Implement Security Policies and Governance: written policy covering access control, data protection, and system use; governance roles/responsibilities; reference to at least 1 standard (ISO 27001, NIST CSF); evidence of how policies were communicated and enforced in a system.

## Status summary

| Sub-requirement | Status | Notes |
|-----------------|--------|-------|
| Written policy: access control, data protection, system use | ✅ | Section A |
| Governance roles and responsibilities | ✅ | Section B (RACI) |
| Reference to a standard | ✅ | NIST CSF 2.0 and ISO/IEC 27001:2022, section C |
| Enforcement in a system | ✅ | OPNsense rules, ufw, Ubuntu ACLs (real, linked) |
| Communication | 🟡 | Published in this GitHub repo; acknowledgment form not yet signed |

## Evidence from my lab (real, linked)

- Policy foundation: [Cybersecurity Basics 1 Rubric 2](../cybersecurity_basics_1/Cybersecurity%20Basics%201%20Project,%20Rubric%202%20of%204.pdf) (Access Control & MFA, Data Encryption & Handling, Patch Management & Endpoint)
- Network enforcement: [Week 9 Day 4](../Network_Lab/documents/home%20lab%203-month%20project%20week%209/Home%20Lab%20Project%20Week%209,%20Day%204.pdf), [Week 10 Day 3](../Network_Lab/documents/home%20lab%203-month%20project%20week%2010/Home%20Lab%20Project%20Week%2010,%20Day%203.pdf)
- Host enforcement (ufw) and test results: [Week 10 Day 1](../Network_Lab/documents/home%20lab%203-month%20project%20week%2010/Home%20Lab%20Project%20Week%2010,%20Day%201%20new.pdf)
- User/ACL enforcement: [Network Security 1 Rubric 4](../network_security_1/Network%20Security%201%20Rubric%204%20revised.pdf)

## Deliverable

### A. Home Lab Information Security Policy (v1.0, 2026-12-02)

**Purpose and scope.** Protect the confidentiality, integrity and availability of the home lab: Windows 11 host "Haitham", VirtualBox VMs (Kali, Ubuntu, OPNsense, practice targets), LogSentinel and its reports, and this GitHub repository.

**A.1 Access control**

1. Least privilege: every user and host gets only the access its role needs.
2. Network access to the DMZ server is allowed only from the admin workstation (KALI_ADMIN) on TCP 22 and 80; all other LAN to DMZ traffic is denied and logged.
3. The DMZ may not initiate connections to the LAN or to the firewall.
4. Hosts run a default-deny inbound host firewall.
5. Administrative rights (sudo) only for named admin accounts (`adminuser`); analysts get read-only access through ACLs.
6. Passwords: minimum 14 characters, unique per system; MFA where the system supports it (from CB1).
7. Access is reviewed monthly and after every lab change; unused accounts are removed.

**A.2 Data protection**

1. Classification: Confidential (firewall configs/backups, real host logs and LogSentinel reports, API keys), Internal (lab notes, captures), Public (sanitised documentation in this repo).
2. Secrets (`.env`, API keys) are never committed to Git; only `.env.example` is published.
3. Reports containing real host logs stay off the repository; only sanitised summaries are published.
4. Data sent to external AI services is redacted (public IPs, emails) by default.
5. Encryption: AES-256 at rest where available (BitLocker on the host), TLS 1.2+ in transit (CB1 specifies TLS 1.3 as the target).
6. Backups: OPNsense configuration export and VM exports before major changes.

**A.3 Acceptable system use**

1. Lab systems are used only for authorised learning activities.
2. Offensive tools (Nmap, Metasploit, SET) are used only against my own lab VMs on isolated networks; never against third-party systems or real people.
3. Intentionally vulnerable machines (e.g. Metasploitable2) are never bridged to a real network.
4. Live malware is not downloaded; analysis uses hash lookups or safe test files.
5. Systems are patched on schedule: critical within 72 hours, high within 14 days (CB1).

**A.4 Compliance and exceptions.** Exceptions are documented with a reason, owner and expiry date. Violations trigger review and rule correction.

### B. Governance roles (RACI)

| Activity | Policy owner (me as lab owner) | System admin (me, adminuser) | Analyst (analyst account) | Instructor / reviewer |
|----------|-------------------------------|------------------------------|---------------------------|----------------------|
| Approve policy and exceptions | A | C | I | C |
| Maintain firewall rules | A | R | I | I |
| Manage users and ACLs | A | R | I | - |
| Monitor logs and alerts | A | R | R | I |
| Incident response | A | R | C | I |
| Annual policy review | R/A | C | C | C |

R = Responsible, A = Accountable, C = Consulted, I = Informed.

### C. Mapping to standards

| Policy area | NIST CSF 2.0 | ISO/IEC 27001:2022 Annex A |
|-------------|--------------|----------------------------|
| Governance, roles, policy | GV.PO (Policy), GV.RR (Roles, Responsibilities, Authorities) | 5.1 Policies for information security, 5.2 Roles and responsibilities |
| Asset inventory and risk | ID.AM, ID.RA | 5.9 Inventory of assets, 5.12 Classification |
| Access control | PR.AA (Identity Management, Authentication and Access Control) | 5.15 Access control, 5.18 Access rights, 8.2 Privileged access rights, 8.5 Secure authentication |
| Data protection | PR.DS (Data Security) | 5.33 Protection of records, 8.13 Information backup, 8.24 Use of cryptography |
| Network security | PR.IR (Technology Infrastructure Resilience) | 8.20 Networks security, 8.22 Segregation of networks |
| Patch / vulnerability management | ID.RA, PR.PS (Platform Security) | 8.8 Management of technical vulnerabilities |
| Monitoring | DE.CM (Continuous Monitoring), DE.AE | 8.15 Logging, 8.16 Monitoring activities |
| Incident response | RS.MA, RS.AN, RC.RP | 5.24-5.28 Incident management, evidence collection |
| Acceptable use | GV.PO | 5.10 Acceptable use of information and other associated assets |

### D. Enforcement evidence (how the policy is applied in systems)

| Policy statement | Technical enforcement (real) | Evidence |
|------------------|------------------------------|----------|
| A.1.2 Only admin workstation to DMZ on 22/80 | OPNsense LAN rule KALI_ADMIN to UBUNTU_SRV, SRV_ALLOWED_PORTS; block LAN net to DMZ net (logged) | Wk9 Day 4 |
| A.1.3 DMZ cannot initiate to LAN/firewall | OPNsense DMZ block rules, final default deny outbound | Wk10 Day 3 |
| A.1.4 Host default deny | `sudo ufw default deny incoming` + allow from 192.168.10.10 to 22/80; `nc -zv` tests | Wk10 Day 1 |
| A.1.5 Admin vs analyst | `usermod -aG sudo adminuser`; analyst read-only ACL via `setfacl` on /home/labdata | NetSec1 Rubric 4 |
| A.2.2 Secrets not in Git | Only `.env.example` is in [tools/logsentinel](../tools/logsentinel/) | Repository contents |
| A.2.4 Redaction | LogSentinel redacts public IPs/emails unless `--no-redact` | [logsentinel.py](../tools/logsentinel/logsentinel.py) |

### E. Communication

- Published: this policy is published in my GitHub repository (and therefore available to my instructor and reviewers).
- Acknowledgment: every lab user signs the form below before receiving an account.

| Name | Role | I have read and accept the Home Lab Information Security Policy v1.0 | Date | Signature |
|------|------|----------------------------------------------------------------------|------|-----------|
| Mostafa Hirch | Owner / admin | [ ] | | |
| | Analyst | [ ] | | |

## To complete in the lab

- [ ] Sign the acknowledgment form (above)
- [ ] Screenshot: R4_opnsense_rules.png (LAN and DMZ rule tables)
- [ ] Screenshot: R4_ufw_status.png (`sudo ufw status verbose` on Ubuntu)
- [ ] Screenshot: R4_getfacl.png (`getfacl /home/labdata`)
- [ ] Screenshot: R4_nc_tests.png (`nc -zv 192.168.20.10 22 80 443` from Kali)

## Sources

- NIST Cybersecurity Framework (CSF) 2.0, February 2024, https://www.nist.gov/cyberframework
- ISO/IEC 27001:2022 and ISO/IEC 27002:2022 (Annex A controls)
- My [Cybersecurity Basics 1 Rubric 2](../cybersecurity_basics_1/Cybersecurity%20Basics%201%20Project,%20Rubric%202%20of%204.pdf)
