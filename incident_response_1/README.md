# Incident Response 1

**Student:** Mostafa Hirch · **Program:** DAE 6-month Cybersecurity Cohort · **Semester 6:** 11/09/26 – 12/03/26 · **Points:** 6

Lab platform: VirtualBox on my Windows 11 host. Firewall: OPNsense (LAN 192.168.10.0/24, DMZ 192.168.20.0/24). **Kali Linux replaces Parrot OS** (instructor-approved). Hosts: Kali 192.168.10.10, Ubuntu 192.168.20.10, and my MacBook as the macOS log source. Earlier weeks used other address plans: UTM 192.168.64.0/24 (Wk3–5) and VirtualBox host-only 192.168.78.0/24 (Wk5–7). Each document says which one it refers to.

> **Honesty note.** Wazuh, Volatility, memory/disk acquisition and macOS log ingestion have **not** been executed yet. This folder holds (a) real evidence from my lab, linked to the source PDFs, (b) fully written IR deliverables (playbooks, rules, scripts, matrices, RCA, report), and (c) exact commands with empty result tables for the remaining hands-on work. Nothing here is invented output.

## Rubric scorecard

| # | Criterion | Status | Document | Key evidence |
|---|---|---|---|---|
| 1 | IR Environment Setup | 🟡 Wireshark ✅ · rules written · Wazuh/Volatility/macOS ingest ⬜ | [Rubric_1_IR_Environment_Setup.md](Rubric_1_IR_Environment_Setup.md) | Real capture filters (Wk5–6); [`wazuh/local_rules.xml`](wazuh/local_rules.xml); LiME header failure (DF1 R1) |
| 2 | Incident Detection and Analysis | 🟡 Classification of 3 real incidents ✅ · Wazuh analysis + login investigation ⬜ | [Rubric_2_Incident_Detection_and_Analysis.md](Rubric_2_Incident_Detection_and_Analysis.md) | Wk6 SYN scan, Wk5 `labuser:labpass` exposure, 2026-11-09 4104 alert |
| 3 | Incident Response and Containment | 🟡 Isolation/segmentation/firewall ✅ · playbook ✅ written · evidence preservation ⬜ | [Rubric_3_Incident_Response_and_Containment.md](Rubric_3_Incident_Response_and_Containment.md) | OPNsense rules Wk9–11, ufw Wk5/Wk10, "blocked ping and nmap" Wk11 |
| 4 | Digital Evidence Management | 🟡 Live-collection script + CoC form + procedures written · execution ⬜ | [Rubric_4_Digital_Evidence_Management.md](Rubric_4_Digital_Evidence_Management.md) | `sudo ss -tulpn` / `ufw status` (Wk5 Day1); [`scripts/ir_live_collect.sh`](scripts/ir_live_collect.sh) |
| 5 | IR Documentation & Reporting | ✅ Playbooks, tracker, report, tool docs (a few follow-up screenshots ⬜) | [Rubric_5_IR_Documentation_and_Reporting.md](Rubric_5_IR_Documentation_and_Reporting.md) | [`incident_tracker.csv`](incident_tracker.csv) (3 real incidents); NIST-format report INC-2026-003 |
| 6 | Post-Incident Procedures | 🟡 RCA ✅ (real Wk5 Day1 event) · recovery procedures + checklist written · checklist run ⬜ | [Rubric_6_Post_Incident_Procedures.md](Rubric_6_Post_Incident_Procedures.md) | ufw silent-drop RCA; Wk12 Day1 backups; Wk12 Day3 lessons |

Legend: ✅ Evidenced or complete written deliverable · 🟡 Partial · ⬜ To complete in lab

## Folder contents

| Path | What it is |
|---|---|
| `Rubric_1` … `Rubric_6` | One document per criterion (requirement, status, evidence, deliverable, lab steps, sources) |
| [`wazuh/local_rules.xml`](wazuh/local_rules.xml) | Custom Wazuh rules 100100–100122 (brute force, new user/root shell, port scan) |
| [`scripts/ir_live_collect.sh`](scripts/ir_live_collect.sh) | Live-response collector with SHA-256 manifest |
| [`incident_tracker.csv`](incident_tracker.csv) | Incident tracking system (real incidents only) |
| [`screenshots/`](screenshots/) | Put lab screenshots here, named `R<n>_<desc>.png` |

## ⚙️ Lab build sequence to finish this course

**RAM first.** Wazuh all-in-one (indexer, manager and dashboard) needs **about 4 GB minimum and 8 GB recommended**. During these sessions, run only OPNsense (1 GB), Kali (2 GB), Ubuntu (1–2 GB) and Wazuh (4–6 GB). Shut down Metasploitable and other VMs and close heavy host apps. If the host cannot spare 4 GB, use **Wazuh Docker single-node** on the Windows host or install the all-in-one on the existing Ubuntu VM with its RAM temporarily raised. Agents go on **Kali 192.168.10.10**, **Ubuntu 192.168.20.10** (the SSH target) and the **macOS host**.

### Session 1 – SIEM + collection (about 3 h)

- [ ] 0. Snapshot OPNsense, Kali and Ubuntu as `Baseline-clean`; download the OPNsense XML; `Get-FileHash` both (R6)
- [ ] 1. Import the Wazuh OVA (or run `curl -sO https://packages.wazuh.com/4.x/wazuh-install.sh && sudo bash ./wazuh-install.sh -a`). NIC1 `intnet` 192.168.10.20, NIC2 bridged (R1 §1)
- [ ] 2. OPNsense: alias `WAZUH_MGR`; DMZ rule pass UBUNTU_SRV → WAZUH_MGR TCP 1514/1515; remote syslog of filterlog → 192.168.10.20:514 (R1 §2)
- [ ] 3. Install the agent on Kali and Ubuntu (`WAZUH_MANAGER=192.168.10.20`); add the auth.log/journald `<localfile>`; `sudo ufw logging on` on Ubuntu (R1 §3)
- [ ] 4. Install the macOS agent (pkg, `/Library/Ossec/`) with the `macos` log query (R1 §3)
- [ ] 5. Copy `wazuh/local_rules.xml` to the manager, test with `wazuh-logtest`, restart the manager (R1 §4)
- [ ] 6. Screenshots: 3 agents Active; Kali and macOS events in Threat Hunting
- [ ] 7. Rule tests: SSH failures → 100100/100101; `useradd irtest` → 100110; `sudo -i` → 100111; `nmap -sS` → 100120/100122 (R1 §4)

### Session 2 – Investigation, evidence, recovery (about 3 h)

- [ ] 8. Suspicious-login scenario from Kali (and the Mac); correlate Ubuntu auth.log + macOS `log show` + OPNsense + Wazuh; fill in the timeline and validation tables (R2 §2)
- [ ] 9. Snapshot Ubuntu `--live`; run `scripts/ir_live_collect.sh INC-2026-004 /mnt/evidence`; record the manifest hash (R4 §1)
- [ ] 10. Memory: LiME (`make` after `linux-headers-$(uname -r)`) or `VBoxManage debugvm dumpvmcore`; hash; build the ISF with dwarf2json; `vol linux.pslist / linux.bash / linux.sockstat` (R1 §6, R4 §2)
- [ ] 11. Capture a pcap during step 8 (`tcpdump -w`), tar the file-system artifacts, and hash both (R3 §2)
- [ ] 12. Disk image: `VBoxManage clonemedium` or `dc3dd ... hash=sha256`; verify the hashes (R4 §3)
- [ ] 13. Fill in the chain-of-custody form E-01…E-05 (R4 §4) and add INC-2026-004 to `incident_tracker.csv`
- [ ] 14. Containment drill: `setlinkstate1 off` → quarantine intnet → OPNsense `IR_BLOCKLIST` → `ufw insert 1 deny` → stop vsftpd; run the verification table (R3 §3)
- [ ] 15. Build the combined macOS + Kali `timeline.csv` (R4 §5)
- [ ] 16. Restore Ubuntu from `Baseline-clean` and run the 16-point recovery validation checklist (R6 §3)
- [ ] 17. Optional: decode the INC-2026-002 PowerShell block if it is still in the event log; save `tpm.msc` / `manage-bde -status` output for INC-2026-003 (R5)

## Remaining lab work (summary)

- [ ] Wazuh deployed and 3 agents active (Kali, Ubuntu, macOS), with ingestion screenshots
- [ ] Custom rules 100100 / 100110 / 100120 seen firing
- [ ] Volatility 3 + ISF symbols working; one memory image analysed
- [ ] Suspicious-login investigation with a correlated timeline
- [ ] Hashed evidence: pcap, file-system artifacts, memory, disk; chain of custody filled in
- [ ] Containment drill executed and verified
- [ ] Recovery validation checklist executed

## Main sources

- Network lab weekly docs: [`../Network_Lab/documents/`](../Network_Lab/documents/) (Weeks 4–12)
- [AI Integration in the Home Lab](../learning/_Documentation%20of%20AI%20Integration%20in%20the%20Home%20Lab.pdf) · [LogSentinel](../tools/logsentinel/README.md)
- [Digital Forensics 1 Rubric 1](../digital_forensics_1/Digital%20Forensics%201%20Rubric%201.pdf) · [Cybersecurity Basics 1 Rubric 2](../cybersecurity_basics_1/Cybersecurity%20Basics%201%20Project,%20Rubric%202%20of%204.pdf)
