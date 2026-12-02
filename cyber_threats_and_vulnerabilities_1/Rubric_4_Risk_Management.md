# Rubric 4: Develop and Apply Risk Management Strategies

## Rubric requirement (verbatim)

> Develop and Apply Risk Management Strategies: risks identified from vulnerability scan results incl. 2 critical risks with explanations, treatment recommendations, and basic mitigation steps; 1 risk monitoring procedure showing how to track identified risks; justification.

## Status summary

| Sub-requirement | Status | Notes |
|-----------------|--------|-------|
| Risks identified from scan results | ✅ | Derived from the real scan [nmap-scan.rtf](../nmap-scan.rtf) |
| 2 critical risks with explanation | ✅ | R-01 bindshell, R-02 vsftpd 2.3.4 backdoor |
| Treatment recommendations and mitigation steps | ✅ | Section C |
| Risk monitoring procedure | ✅ | Section D |
| Justification | ✅ | Section E |
| First monitoring cycle executed (re-scan + ndiff) | ⬜ | Review log empty until run |

## Evidence from my lab (real, linked)

- Real scan: [nmap-scan.rtf](../nmap-scan.rtf) (`nmap -Pn -p- -sV 192.168.64.4`, 2026-11-09). Classification in [Rubric 2](Rubric_2_Vulnerability_Assessment.md).
- Wk6: the Ubuntu target ran vsftpd 3.0.5, and in Wk7 the vsftpd 2.3.4 backdoor attempt against it failed because the version was patched. This shows that "mitigate by upgrading" works: [Week 6 Day 1](../Network_Lab/documents/home%20lab%203-month%20project%20week%206/Home%20Lab%20Project%20Week%206,%20Day%201.pdf), [Week 7 Day 4](../Network_Lab/documents/home%20lab%203-month%20project%20week%207/Home%20Lab%20Project%20Week%207%20day%204.pdf)
- Network segmentation controls available for treatment: OPNsense rules [Week 9 Day 4](../Network_Lab/documents/home%20lab%203-month%20project%20week%209/Home%20Lab%20Project%20Week%209,%20Day%204.pdf), [Week 10 Day 3](../Network_Lab/documents/home%20lab%203-month%20project%20week%2010/Home%20Lab%20Project%20Week%2010,%20Day%203.pdf)
- LogSentinel for recurring monitoring: [tools/logsentinel/README.md](../tools/logsentinel/README.md)

## Deliverable

### A. Risk scoring method

Likelihood (L) and Impact (I) on 1-5 scales; Risk = L x I.

| Score | Rating | Required action |
|-------|--------|-----------------|
| 20-25 | Critical | Treat immediately (within 72 h, matching my CB1 patch policy for critical items) |
| 12-19 | High | Treat within 14 days |
| 6-11 | Medium | Plan treatment |
| 1-5 | Low | Accept and monitor |

Context assumption: risks are scored as if Metasploitable2 were a server on a real internal network. In my lab it is an isolated practice target, which is itself the current control.

### B. Risk register (from the scan)

| ID | Risk | Source finding | L | I | Score | Rating | Treatment |
|----|------|----------------|---|---|-------|--------|-----------|
| R-01 | Unauthenticated root shell on 1524 gives anyone full control | V-01 | 5 | 5 | 25 | Critical | Mitigate (remove) |
| R-02 | vsftpd 2.3.4 backdoor allows remote command execution | V-02, CVE-2011-2523 | 5 | 5 | 25 | Critical | Mitigate (upgrade/remove) |
| R-03 | UnrealIRCd backdoor on 6667/6697 | V-03, CVE-2010-2075 | 4 | 5 | 20 | Critical | Avoid (remove IRC) |
| R-04 | distccd remote command execution | V-04, CVE-2004-2687 | 4 | 5 | 20 | Critical | Avoid (disable) |
| R-05 | Samba command injection | V-05, CVE-2007-2447 | 4 | 5 | 20 | Critical | Mitigate (upgrade, restrict 139/445) |
| R-06 | Credential theft over cleartext telnet/FTP/r-services/VNC | V-09, V-10 | 4 | 4 | 16 | High | Mitigate (replace with SSH/SFTP) |
| R-07 | Database takeover via default credentials (MySQL/PostgreSQL) | V-08 | 3 | 5 | 15 | High | Mitigate |
| R-08 | Tomcat manager / Java RMI / Ruby DRb code execution | V-06, V-07, V-13 | 3 | 5 | 15 | High | Mitigate / avoid |
| R-09 | Old OpenSSH targeted by brute force | V-14 | 3 | 4 | 12 | High | Mitigate (keys only, Fail2Ban) |
| R-10 | Outdated Apache/BIND/Postfix/ProFTPD | V-12, V-15 | 3 | 3 | 9 | Medium | Mitigate (patch cycle) |

### C. Two critical risks in detail

#### R-01: Unauthenticated root bindshell (TCP 1524)

- **Explanation.** Nmap identified a service on 1524 with the banner "Metasploitable root shell". Anyone who can reach the port gets a root command prompt with no password. There is no exploit to write; a plain TCP client is enough. Confidentiality, integrity and availability are all fully lost.
- **Likelihood 5:** trivial, banner advertises it. **Impact 5:** full root.
- **Treatment: Mitigate by removal** (there is no legitimate business use, so "accept" or "transfer" are not reasonable).
- **Mitigation steps**
  1. Contain: block TCP 1524 at the firewall (OPNsense rule on the segment) until removed.
  2. Find what starts it: `sudo ss -tlnp | grep 1524`, then check `/etc/inetd.conf` (on Metasploitable it is an inetd "ingreslock" entry).
  3. Remove the entry, restart inetd, confirm with `sudo ss -tlnp | grep 1524` (no output).
  4. Treat the host as possibly compromised: reinstall from a known-good image if it was ever exposed.
  5. Verify from Kali: `nmap -p 1524 <host>` shows closed.

#### R-02: vsftpd 2.3.4 backdoor (TCP 21)

- **Explanation.** The detected version string vsftpd 2.3.4 is associated with a 2011 supply-chain incident where the distributed source contained a backdoor (CVE-2011-2523) that opens a root shell on TCP 6200 when triggered. FTP is also cleartext (my Wk5 Day4 capture showed FTP credentials in Wireshark).
- **Likelihood 5:** public exploit modules exist. **Impact 5:** root command execution.
- **Treatment: Mitigate** (upgrade) and, where FTP is not needed, **Avoid** (remove the service).
- **Mitigation steps**
  1. Contain: restrict TCP 21 (and 6200) at the firewall to nothing until fixed.
  2. Replace vsftpd 2.3.4 with the distribution's current package (my Ubuntu target already runs vsftpd 3.0.5, against which the Wk7 backdoor attempt failed) or remove FTP entirely: `sudo apt purge vsftpd`.
  3. Use SFTP over SSH instead of FTP for file transfer.
  4. Verify: `nmap -sV -p 21 <host>` shows a patched version or closed port.

### D. Risk monitoring procedure

| Element | Procedure |
|---------|-----------|
| Owner | Me (lab administrator). Each register row has an owner field |
| Baseline | Save the scan in XML: `nmap -Pn -p- -sV -oX baseline_YYYYMMDD.xml <host>` |
| Cadence | Weekly re-scan while risks are open; monthly once all Critical/High are closed; immediately after any change |
| Change detection | `nmap -Pn -p- -sV -oX scan_YYYYMMDD.xml <host>` then `ndiff baseline_YYYYMMDD.xml scan_YYYYMMDD.xml`. Any new port or version change opens/updates a register row |
| Log monitoring | Run LogSentinel on the lab hosts (`sudo python3 logsentinel.py --hours 168 --offline`) weekly; brute-force, port-scan or new-user findings against a register asset raise that risk's likelihood |
| Firewall review | Monthly export of the OPNsense config (System > Configuration > Backups > Download) and review of logged block rules |
| Register fields | ID, asset, risk, source finding, L, I, score, treatment, owner, due date, status (Open / In treatment / Closed / Accepted), last verified, next review |
| Closure | A risk is closed only when a verification scan shows the fix (attach `ndiff` output) |
| Escalation | Any new Critical or a risk past its due date goes to the top of the next review |

Review log (to fill each cycle):

| Date | Scan file | ndiff changes | Risks updated | Next review |
|------|-----------|---------------|---------------|-------------|
| | | | | |

### E. Justification

- R-01 and R-02 are chosen as the two critical risks because they need no credentials, give root, and have public, reliable exploitation; they score the maximum 25.
- Removal/upgrade is preferred over compensating controls because the services have no business purpose in the lab and the fix is cheap.
- Monitoring uses tools I already run (Nmap, LogSentinel, OPNsense), so the procedure is realistic for a one-person lab; `ndiff` makes changes objective and repeatable.

## To complete in the lab

```bash
# Kali, on the network that reaches the target
nmap -Pn -p- -sV -oX baseline_$(date +%Y%m%d).xml 192.168.64.4
# after a change or one week later
nmap -Pn -p- -sV -oX scan_$(date +%Y%m%d).xml 192.168.64.4
ndiff baseline_YYYYMMDD.xml scan_YYYYMMDD.xml
```

- [ ] Screenshot: R4_baseline_scan.png
- [ ] Screenshot: R4_ndiff_output.png
- [ ] Fill the review log row for the first cycle

## Sources

- NIST SP 800-30 Rev. 1, Guide for Conducting Risk Assessments
- NIST SP 800-40 Rev. 4, Enterprise Patch Management Planning
- ISO/IEC 27005:2022, information security risk management
- Nmap `ndiff` documentation, https://nmap.org/ndiff/
