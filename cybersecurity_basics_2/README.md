# Cybersecurity Basics 2

DAE 6-month cybersecurity cohort, Semester 6 (11/09/26 - 12/03/26). Student: Mostafa Hirch.

This course builds on Cybersecurity Basics 1 and applies its plans to my home lab (Kali, Ubuntu, OPNsense on VirtualBox, Windows 11 host "Haitham") and to LogSentinel, my log-triage tool. Real evidence is linked. Policies, plans and playbooks are complete written deliverables. Hands-on items not yet run are marked ⬜ with exact commands.

Status legend: ✅ Evidenced (linked) · 🟡 Partial · ⬜ To complete in lab

## Rubric scorecard

| # | Criterion | Status | Document | Key evidence |
|---|-----------|--------|----------|--------------|
| 1 | Advanced Cybersecurity Defense Strategies | 🟡 | [Rubric_1_Defense_Strategies.md](Rubric_1_Defense_Strategies.md) | OPNsense least-privilege aliases/rules (Wk9-10), ufw default deny (Wk10), DMZ default-deny egress; supply-chain checksum verification ⬜ |
| 2 | Incident Response and Handling | 🟡 | [Rubric_2_Incident_Response.md](Rubric_2_Incident_Response.md) | Wireshark/tcpdump captures (Wk5-6), real LogSentinel 4104/TPM alerts; chain-of-custody hashes ⬜ |
| 3 | SOC Fundamentals | 🟡 | [Rubric_3_SOC_Fundamentals.md](Rubric_3_SOC_Fundamentals.md) | LogSentinel runs 2026-11-09 to 11-23, Wireshark scan analysis (Wk6) |
| 4 | Security Policies and Governance | 🟡 (policy ✅, acknowledgment ⬜) | [Rubric_4_Policy_and_Governance.md](Rubric_4_Policy_and_Governance.md) | Policy mapped to NIST CSF 2.0 and ISO 27001:2022; enforced by OPNsense, ufw, Ubuntu ACLs |
| 5 | Effective Security Documentation | ✅ (screenshots 🟡) | [Rubric_5_Security_Documentation.md](Rubric_5_Security_Documentation.md), [knowledge_base/](knowledge_base/README.md) | DMZ firewall procedure (Wk10 Day 3), patch guide, 3 playbooks, knowledge base |

## Remaining lab work

- [ ] R1: Verify SHA256 checksums of the Kali ISO/image, VirtualBox 7.2.20 installer and Extension Pack, and OPNsense image against official values; screenshot `Get-FileHash` / `sha256sum`
- [ ] R1: Screenshot OPNsense LAN and DMZ rule pages and `sudo ufw status verbose` on Ubuntu
- [ ] R2: Hash the evidence files (pcap, LogSentinel report) and fill the chain-of-custody form
- [ ] R3: Screenshot the two LogSentinel alerts (reports kept outside the repo) and the Wk6 Wireshark conversation statistics
- [ ] R4: Sign the policy acknowledgment form; screenshot enforcement checks (`nc -zv`, `getfacl`)
- [ ] R5: Run the patch guide once on Kali and Ubuntu and record the results table
