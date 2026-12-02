# Cyber Threats and Vulnerabilities 1

DAE 6-month cybersecurity cohort, Semester 6 (11/09/26 - 12/03/26). Student: Mostafa Hirch.

This folder documents my work for the five rubric criteria. Real lab evidence is linked to its source. Written deliverables (classifications, risk analysis, procedures) are complete documents. Hands-on tasks I have not yet run are listed under "To complete in the lab" with exact commands and empty result tables. I do not claim results I have not produced.

Status legend: ✅ Evidenced (linked) · 🟡 Partial · ⬜ To complete in lab

## Rubric scorecard

| # | Criterion | Status | Document | Key evidence |
|---|-----------|--------|----------|--------------|
| 1 | Identify and Analyze Cyber Threats | 🟡 (malware ✅, APT mapping ✅, SET template ⬜) | [Rubric_1_Threat_Analysis.md](Rubric_1_Threat_Analysis.md) | QuasarRAT VMRay report #32554818 ([evidence PDF](evidence/VMRay_QuasarRAT_Dynamic_Analysis_Report_32554818.pdf)); APT10/menuPass Operation Cloud Hopper ATT&CK mapping |
| 2 | Apply Vulnerability Assessment Techniques | 🟡 (analysis ✅, screenshots/OpenVAS ⬜) | [Rubric_2_Vulnerability_Assessment.md](Rubric_2_Vulnerability_Assessment.md) | Real `nmap -Pn -p- -sV` scan of Metasploitable2 ([nmap-scan.rtf](../nmap-scan.rtf)), `nmap -sn` discovery (Wk3/Wk4), OPNsense topology (Wk8-11) |
| 3 | Implement Threat Intelligence Principles | 🟡 (IoC analysis ✅ / OpenCTI ⬜) | [Rubric_3_Threat_Intelligence.md](Rubric_3_Threat_Intelligence.md) | 2 real IoCs from the QuasarRAT report (C2 domain/IP, SHA256 + mutex), plus 2 lab indicators. OpenCTI not deployed |
| 4 | Develop and Apply Risk Management Strategies | ✅ (evidence screenshots 🟡) | [Rubric_4_Risk_Management.md](Rubric_4_Risk_Management.md) | Risk register derived from the real scan, 2 critical risks, monitoring procedure |
| 5 | Implement Security Monitoring and Incident Response | 🟡 | [Rubric_5_Monitoring_and_IR.md](Rubric_5_Monitoring_and_IR.md) | LogSentinel rules + test (synthetic data), real 2026-11-09 EventID 4104 HIGH alert triage |

## Remaining lab work

- [ ] R1 (optional): Screenshot of the VirusTotal Detection tab for SHA256 a63cffc7...c744 (AV detection ratio)
- [ ] R1: SET phishing-awareness template, isolated lab only, instructor-approved, never sent to real people
- [ ] R1 (optional): Screenshot of the ATT&CK Navigator layer for G0045
- [ ] R2: Screenshot of the Metasploitable scan output; re-run `nmap -sn` on the OPNsense LAN/DMZ and record the table
- [ ] R2 (optional): OpenVAS / GVM scan of Metasploitable for comparison
- [ ] R3: Deploy OpenCTI with Docker (RAM permitting) and enable 2 connectors; screenshots
- [ ] R4: Run the first baseline re-scan and `ndiff` comparison; fill the review log
- [ ] R5: Run LogSentinel inside the Ubuntu VM on real auth.log; record the 4104 script-block review outcome
