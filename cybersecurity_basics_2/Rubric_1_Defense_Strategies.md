# Rubric 1: Implement and Explain Advanced Cybersecurity Defense Strategies

## Rubric requirement (verbatim)

> Implement and Explain Advanced Cybersecurity Defense Strategies: Zero Trust with access controls enforced across at least 2 security layers; Defense in Depth with at least 3 layers described and applied to a system architecture; Supply Chain Security: 1 example where supply chain risks were identified and mitigated; 1 advanced security model (Bell-LaPadula or Clark-Wilson) and how it was applied to secure a system.

## Status summary

| Sub-requirement | Status | Notes |
|-----------------|--------|-------|
| Zero Trust, access controls on >= 2 layers | ✅ | Network layer (OPNsense aliases/rules) + host layer (ufw default deny) + DMZ egress deny |
| Defense in Depth, >= 3 layers on a real architecture | ✅ | Applied to my OPNsense lab |
| Supply chain: risk identified and mitigated | 🟡 | Risk and mitigation written; checksum verification not yet evidenced |
| Bell-LaPadula applied | 🟡 | Design mapping to my lab trust levels and Ubuntu ACL roles (explanation, not a formal MLS system) |
| Screenshots of rules | ⬜ | See checklist |

## Evidence from my lab (real, linked)

- OPNsense aliases and LAN rules (KALI_ADMIN 192.168.10.10, UBUNTU_SRV 192.168.20.10, SRV_ALLOWED_PORTS 22,80; LAN to DMZ default block, logged): [Week 9 Day 4](../Network_Lab/documents/home%20lab%203-month%20project%20week%209/Home%20Lab%20Project%20Week%209,%20Day%204.pdf)
- Host firewall layer on Ubuntu (`sudo ufw default deny incoming`, allow only from 192.168.10.10 to 22 and 80) and `nc -zv` tests showing only 22/80/ICMP allowed: [Week 10 Day 1](../Network_Lab/documents/home%20lab%203-month%20project%20week%2010/Home%20Lab%20Project%20Week%2010,%20Day%201%20new.pdf)
- DMZ egress rules (DNS to DMZ address; block DMZ to LAN; block DMZ to firewall; allow 80/443 to non-private; final "Default deny DMZ outbound", logged): [Week 10 Day 3](../Network_Lab/documents/home%20lab%203-month%20project%20week%2010/Home%20Lab%20Project%20Week%2010,%20Day%203.pdf)
- Verification by traffic: "I managed to block the ping from Kali / And the nmap too"; Wireshark showed "(no response found!)": [Week 11 Day 1](../Network_Lab/documents/home%20lab%203-month%20project%20week%2011/Home%20Lab%20Project%20Week%2011,%20Day%201.pdf)
- Software sources: VirtualBox-7.2.20-175154-Win.exe and Oracle_VirtualBox_Extension_Pack-7.2.20.vbox-extpack downloaded in [Week 3 Day 1](../Network_Lab/documents/home%20lab%203-month%20project%20week%203/Home%20Lab%20Project%20Week%203,%20Day%201.pdf); OPNsense image downloaded as `.bz2` and extracted in [Week 8 Day 1](../Network_Lab/documents/home%20lab%203-month%20project%20week%208/Home%20Lab%20Project%20Week%208,%20Day%201.pdf). Neither document records a checksum check.
- Ubuntu users/ACLs (adminuser with sudo, analyst read-only on /home/labdata via setfacl): [Network Security 1 Rubric 4](../network_security_1/Network%20Security%201%20Rubric%204%20revised.pdf)
- Earlier Defense-in-Depth table: [Network Security 1 Rubric 2](../network_security_1/Network%20Security%201%20Project%20Rubic%202.docx)

## Deliverable

### A. Zero Trust in my lab

Principles applied: never trust by network location, explicit allow per identity/host and port, least privilege, assume breach, log everything that is denied.

| Layer | Control (real) | Zero Trust principle |
|-------|---------------|----------------------|
| 1. Network (OPNsense) | Only KALI_ADMIN may reach UBUNTU_SRV, only on SRV_ALLOWED_PORTS 22/80, plus ICMP echo; everything else LAN to DMZ is blocked and logged; default "allow LAN to any" rules disabled; WAN has no pass rules | Explicit, per-host allow; default deny |
| 2. Host (Ubuntu ufw) | `default deny incoming`; allow 22 and 80 **only from 192.168.10.10** | Do not trust the network even behind the firewall |
| 3. Segment egress (OPNsense DMZ) | DMZ cannot initiate to LAN or the firewall; only DNS and web out; final deny logged | Assume breach: a compromised server cannot pivot |
| 4. Identity (Ubuntu) | Separate `adminuser` (sudo) and `analyst` (read-only ACL) | Least privilege per user |

Gap to full Zero Trust: no MFA or identity-aware proxy yet (my Network Security 2 Rubric 2 Authelia plan was not executed), and SSH still uses passwords.

### B. Defense in Depth applied to the lab architecture

```mermaid
flowchart TB
    A[Perimeter: OPNsense WAN, no inbound pass rules] --> B[Network segmentation: LAN 192.168.10.0/24 / DMZ 192.168.20.0/24, alias-based rules, DMZ egress deny]
    B --> C[Host: ufw default deny on Ubuntu, only 22/80 from Kali]
    C --> D[Identity and access: adminuser vs analyst, setfacl read-only]
    D --> E[Data: protected /home/labdata, backups: OPNsense XML + VM exports]
    E --> F[Detection: Wireshark captures, OPNsense logged rules, LogSentinel]
```

| Layer | What it stops | Real control |
|-------|---------------|--------------|
| Perimeter | Inbound from outside | WAN without pass rules |
| Network | Lateral movement between segments | LAN/DMZ rules, logged blocks |
| Host | Traffic that bypasses or leaks through the firewall | ufw default deny |
| Identity | Misuse of accounts | sudo only for adminuser, ACLs |
| Data / recovery | Loss of configuration and systems | OPNsense backup (System > Configuration > Backups > Download), VM baselines |
| Detection | Undetected attacks | Logged rules, Wireshark, LogSentinel |

Proof the layers overlap: when the network layer allowed Kali to reach the server, the host layer still limited it to 22/80 (Wk10 Day 1 `nc -zv` tests).

### C. Supply chain security example

| Item | Detail |
|------|--------|
| Assets | Kali Linux image, VirtualBox 7.2.20 installer + Extension Pack, OPNsense installer image |
| Risk identified | A tampered or spoofed download (mirror compromise, typo-squatted site, man-in-the-middle) would put a backdoor below every security control in the lab, the same pattern as SolarWinds/SUNBURST and the vsftpd 2.3.4 backdoored release I found in my own scan |
| Extra risk found | The Extension Pack runs with high privilege on the Windows host; OPNsense image came compressed (`.bz2`) from a mirror |
| Mitigations | 1. Download only from official sites (kali.org, virtualbox.org, opnsense.org). 2. Verify the published SHA-256 checksum. 3. Where offered, verify the GPG signature of the checksum file (Kali, OPNsense). 4. Keep the version numbers in my documentation so I can track advisories. 5. Patch regularly (Rubric 5 patch guide) |
| Status | Steps 1 and 4 are evidenced (Wk3 Day 1, Wk8 Day 1). Steps 2-3 are not yet evidenced and are in the checklist below |

### D. Bell-LaPadula applied to the lab

Bell-LaPadula protects **confidentiality** with two rules: no read up (simple security property) and no write down (star property).

| Security level | Lab objects | Subjects cleared |
|----------------|------------|------------------|
| High (Confidential) | OPNsense configuration and backups, /home/labdata, LogSentinel reports with real host logs | adminuser, Kali admin workstation |
| Medium (Internal) | DMZ server data and service logs | analyst (read) |
| Low (Public) | Content served on HTTP 80, this GitHub repo | Everyone |

| BLP rule | How my lab implements it |
|----------|--------------------------|
| No read up | analyst cannot read the OPNsense config; the DMZ (lower trust) cannot open connections to the LAN (higher trust): "block DMZ to LAN" and "block DMZ to This Firewall" |
| No write down | Reports with real host logs are kept out of the public repo (`.env` and reports excluded); the analyst has read-only ACL on /home/labdata, so data cannot be copied into lower-level locations by editing it there |
| Trusted subject | adminuser, the only account allowed to declassify (e.g. publish a sanitised summary) |

Limitation: Linux DAC and firewall rules approximate BLP; a real implementation would use mandatory access control (SELinux MLS). Integrity is not covered by BLP; Clark-Wilson or Biba would address it.

## To complete in the lab

Windows host (PowerShell):
```powershell
Get-FileHash .\VirtualBox-7.2.20-175154-Win.exe -Algorithm SHA256
Get-FileHash .\Oracle_VirtualBox_Extension_Pack-7.2.20.vbox-extpack -Algorithm SHA256
# compare with SHA256SUMS on https://www.virtualbox.org/download/hashes/7.2.20/SHA256SUMS
```
Kali / Linux:
```bash
sha256sum OPNsense-*.img.bz2      # compare with the checksum file from opnsense.org
gpg --verify SHA256SUMS.gpg SHA256SUMS   # Kali: after importing the Kali archive key from kali.org
```

| File | Official SHA-256 | Computed SHA-256 | Match? |
|------|------------------|------------------|--------|
| VirtualBox-7.2.20-175154-Win.exe | | | |
| Oracle_VirtualBox_Extension_Pack-7.2.20.vbox-extpack | | | |
| Kali image | | | |
| OPNsense image | | | |

- [ ] Screenshot: R1_hash_verification.png
- [ ] Screenshot: R1_opnsense_lan_rules.png
- [ ] Screenshot: R1_opnsense_dmz_rules.png
- [ ] Screenshot: R1_ufw_status.png (`sudo ufw status verbose`)

## Sources

- NIST SP 800-207, Zero Trust Architecture
- NIST SP 800-161 Rev. 1, Cybersecurity Supply Chain Risk Management
- Bell, D. E. and LaPadula, L. J. (1973/1976), Secure Computer Systems: Mathematical Foundations
- OPNsense firewall rules documentation, https://docs.opnsense.org/manual/firewall.html
- Kali: Downloading Kali Linux and verifying the image, https://www.kali.org/docs/introduction/download-official-kali-linux-images/
