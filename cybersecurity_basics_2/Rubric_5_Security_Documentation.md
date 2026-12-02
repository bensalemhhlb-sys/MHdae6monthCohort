# Rubric 5: Produce Effective Security Documentation

## Rubric requirement (verbatim)

> Produce Effective Security Documentation: procedure document for at least 1 security control implementation; step-by-step guide for 1 task such as patch management or incident reporting; security playbooks for at least 2 IR scenarios; structured knowledge-base repository with at least 3 categorized resources.

## Status summary

| Sub-requirement | Status | Notes |
|-----------------|--------|-------|
| Procedure for 1 security control | ✅ | OPNsense DMZ egress firewall control, based on my executed Wk10 Day 3 work |
| Step-by-step guide (patch management + incident reporting) | ✅ | Written; first recorded patch run ⬜ |
| Playbooks for >= 2 IR scenarios | ✅ | SSH brute force, port scan/recon, suspicious PowerShell |
| Knowledge base with >= 3 categorised resources | ✅ | [knowledge_base/README.md](knowledge_base/README.md), 4 categories |

## Evidence from my lab (real, linked)

- DMZ egress rules and backup steps: [Week 10 Day 3](../Network_Lab/documents/home%20lab%203-month%20project%20week%2010/Home%20Lab%20Project%20Week%2010,%20Day%203.pdf)
- LAN aliases and rules: [Week 9 Day 4](../Network_Lab/documents/home%20lab%203-month%20project%20week%209/Home%20Lab%20Project%20Week%209,%20Day%204.pdf)
- Verification by traffic capture: [Week 11 Day 1](../Network_Lab/documents/home%20lab%203-month%20project%20week%2011/Home%20Lab%20Project%20Week%2011,%20Day%201.pdf)
- Backup / export checklist: [Week 12 Day 1](../Network_Lab/documents/home%20lab%203-month%20project%20week%2012/Home%20Lab%20Project%20Week%2012,%20Day%201.pdf)

## Deliverable

### A. Procedure: Implementing the OPNsense DMZ default-deny egress control

| Field | Value |
|-------|-------|
| Control ID | NET-02 (ISO 27001:2022 A.8.20 / A.8.22; NIST CSF PR.IR) |
| Objective | A compromised DMZ server cannot reach the LAN, the firewall, or arbitrary internet services |
| Scope | OPNsense, interface DMZ em2 (192.168.20.1/24); server Ubuntu 192.168.20.10 |
| Owner | Lab administrator |
| Prerequisites | Admin access to the OPNsense web GUI from Kali 192.168.10.10; alias `Private_Nets` = 10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16 |

Steps:

1. **Back up first:** System > Configuration > Backups > Download configuration (save the XML with the date).
2. Firewall > Aliases: confirm `Private_Nets` exists with the three RFC 1918 ranges.
3. Firewall > Rules > DMZ. Create the rules **in this order** (first match wins):

| # | Action | Protocol | Source | Destination | Port | Log | Description |
|---|--------|----------|--------|-------------|------|-----|-------------|
| 1 | Pass | TCP/UDP | DMZ net | DMZ address | 53 | | DNS to firewall resolver |
| 2 | Block | any | DMZ net | LAN net | any | ✔ | Block DMZ to LAN |
| 3 | Block | any | DMZ net | This Firewall | any | ✔ | Block DMZ to firewall |
| 4 | Pass | TCP | DMZ net | !Private_Nets | 80, 443 | | Updates / web out |
| 5 | Block | any | DMZ net | any | any | ✔ | Default deny DMZ outbound |

4. Save and **Apply changes**.
5. Verify from Ubuntu (192.168.20.10):
   - `nslookup ubuntu.com` (works, rule 1)
   - `curl -I https://ubuntu.com` (works, rule 4)
   - `nc -zv -w 3 192.168.10.10 22` (fails, rule 2)
   - `nc -zv -w 3 192.168.20.1 443` (fails, rule 3)
6. Firewall > Log Files > Live View: confirm the blocked attempts appear with the rule descriptions.
7. Download a new configuration backup and record the change (date, rules, verifier).
8. Rollback: System > Configuration > Backups > restore the pre-change XML.

Verification record:

| Test | Expected | Result | Date |
|------|----------|--------|------|
| DNS | Pass | | |
| HTTPS out | Pass | | |
| DMZ to LAN 22 | Blocked + logged | | |
| DMZ to firewall 443 | Blocked + logged | | |

### B. Step-by-step guide: Patch management for Kali and Ubuntu

Policy targets (from CB1): critical patches within 72 h, high within 14 days.

1. **Check advisories** (Ubuntu Security Notices, Kali news) for anything critical.
2. **Snapshot first:** in VirtualBox Manager select the VM > Snapshots > Take (name: `pre-patch-YYYY-MM-DD`). For OPNsense, download a configuration backup.
3. **Refresh the package lists:** `sudo apt update`
4. **Review what will change:** `apt list --upgradable` (save the output: `apt list --upgradable > upgradable_$(date +%F).txt`)
5. **Apply updates:**
   - Ubuntu: `sudo apt upgrade` (or `sudo apt full-upgrade` when held packages need new dependencies)
   - Kali (rolling): `sudo apt full-upgrade -y`
6. **Reboot if required:** `[ -f /var/run/reboot-required ] && cat /var/run/reboot-required.pkgs; sudo reboot`
7. **Verify:** `uname -r`, `apt list --upgradable` (should be empty), services still running (`systemctl --failed`, `sudo ss -tlnp`), and from Kali `nmap -sV -p 22,80 192.168.20.10`.
8. **Clean up:** `sudo apt autoremove`
9. **Record** the result below. If something breaks, restore the snapshot and open an issue.
10. OPNsense: System > Firmware > Updates > Check for updates, after a configuration backup.

| Date | Host | Packages upgraded | Reboot? | Verification OK? | Snapshot name |
|------|------|-------------------|---------|------------------|---------------|
| | Kali | | | | |
| | Ubuntu | | | | |

### C. Step-by-step guide: Incident reporting

1. Anyone who notices something suspicious reports it **immediately** (do not investigate alone or delete anything).
2. Record: date/time (UTC), reporter, affected host/IP, what was seen, how it was detected (LogSentinel finding, firewall log, user observation), and any action already taken.
3. Preserve evidence: save the LogSentinel report / pcap, compute SHA-256, start the chain-of-custody form ([Rubric 2](Rubric_2_Incident_Response.md)).
4. The handler classifies it with the triage matrix (Rubric 2, section D) and selects a playbook below.
5. Notify: instructor for lab incidents; in an organisation, the regulator deadlines from my CB1 Rubric 4 apply (GDPR Art. 33: 72 hours).
6. Close with a post-incident summary and lessons learned within 14 days.

### D. Incident response playbooks

#### Playbook 1: SSH brute force

| Phase | Actions |
|-------|---------|
| Trigger | LogSentinel "Brute-force" / "Password spraying" (high) or "SUCCESSFUL login ... after N failed attempts" (critical); many `Failed password` lines in `/var/log/auth.log` |
| Triage | `sudo grep "Failed password" /var/log/auth.log | awk '{print $(NF-3)}' | sort | uniq -c | sort -nr | head`; check for a later `Accepted` from the same IP: `sudo grep "Accepted" /var/log/auth.log` |
| Contain | Block the IP: OPNsense block rule (logged) or `sudo ufw insert 1 deny from <IP>`. If a login succeeded: `sudo passwd -l <user>`, `sudo pkill -KILL -u <user>` |
| Eradicate | Check `/etc/passwd` for new users, `crontab -l` / `/etc/cron*`, `~/.ssh/authorized_keys`, `/tmp` executables; remove anything unauthorised |
| Recover | Reset passwords; set `PasswordAuthentication no` and `PermitRootLogin no` in `/etc/ssh/sshd_config`; `sudo systemctl restart ssh`; install Fail2Ban |
| Lessons | Restrict SSH to KALI_ADMIN only (already enforced by OPNsense and ufw); review thresholds |

#### Playbook 2: Port scan / reconnaissance

| Phase | Actions |
|-------|---------|
| Trigger | LogSentinel "Port scan / sweep" (>= 15 ports or >= 10 targets blocked from one source); OPNsense log shows many blocked ports; IDS scan signature |
| Triage | Wireshark: `tcp.flags.syn == 1 && tcp.flags.ack == 0 && ip.src == <IP>`; Statistics > Conversations; is the source an authorised scanner? |
| Contain | If unauthorised: block the source on OPNsense (logged); if internal, isolate that VM (disconnect adapter) |
| Investigate | Which ports answered (SYN-ACK)? Look for follow-up connections to those ports and for exploitation attempts |
| Eradicate / recover | Close unneeded services found by the scan; re-run `nmap -sV` to confirm the attack surface |
| Lessons | Keep default-deny rules logged; confirm scans now get "(no response found!)" as in Wk11 |

#### Playbook 3: Suspicious encoded PowerShell (EventID 4104)

| Phase | Actions |
|-------|---------|
| Trigger | LogSentinel `psbad` "Suspicious PowerShell script block" (high) |
| Triage | Event Viewer > Microsoft > Windows > PowerShell > Operational, ID 4104; decode Base64: `[Text.Encoding]::Unicode.GetString([Convert]::FromBase64String('<b64>'))`; identify user, time, parent process |
| Decide | Known vendor/admin script → document as benign, tune. Unknown, downloads content, or Defender changes (EventID 5007/5001) nearby → incident |
| Contain | Disconnect the host from the network; do not reboot (preserve memory) |
| Eradicate / recover | Full Defender offline scan, remove persistence (Run keys, scheduled tasks), reset credentials, restore from known-good state if needed |
| Lessons | Real case 2026-11-09: AI review judged it not a confirmed compromise; record the decoded purpose to close the case |

### E. Knowledge base

The structured repository is at [knowledge_base/README.md](knowledge_base/README.md) with four categories: Lab Build, Network Security, Incident Response and Forensics, Tools.

## To complete in the lab

- [ ] Run the DMZ verification tests and fill the table in section A. Screenshot: R5_dmz_rules.png, R5_live_log_blocks.png
- [ ] Run the patch guide once on Kali and Ubuntu and fill the table in section B. Screenshot: R5_apt_upgradable.png, R5_patch_verify.png

## Sources

- OPNsense documentation: Firewall rules, Aliases, Backups, https://docs.opnsense.org/
- NIST SP 800-40 Rev. 4, Enterprise Patch Management Planning
- NIST SP 800-61 Rev. 3
- Ubuntu Security Notices, https://ubuntu.com/security/notices
