# Rubric 3 – Incident Response and Containment

[← Back to course README](README.md)

## Rubric requirement (verbatim)

> Incident Response and Containment: network isolation procedures incl. network interface configuration, basic firewall rules, and network segmentation using VirtualBox networking. Evidence preservation using forensic tools for file system artifacts, network traffic captures, and basic memory dumps. Containment playbook: host isolation steps in VirtualBox, network traffic blocking, service shutdown procedures.

## Status summary

| Sub-requirement | Status | Notes |
|---|---|---|
| Network interface configuration | ✅ Evidenced | Wk5 Day1 NAT + Host-Only adapters; Wk8–11 OPNsense em0/em1/em2 and internal networks `intnet`/`dmz`. |
| Basic firewall rules | ✅ Evidenced | OPNsense LAN/DMZ rules (Wk9 Day4, Wk10 Day3); ufw (Wk5 Day1, Wk10 Day1); ping and nmap blocked (Wk11 Day1). |
| Network segmentation using VirtualBox networking | ✅ Evidenced | LAN 192.168.10.0/24 and DMZ 192.168.20.0/24 behind OPNsense. |
| Evidence preservation – network traffic captures | 🟡 Partial | Real captures exist (`telnet-capture.pcap`, `week6-day2-nmap-scan.pcapng`), but no hashes were recorded and the files are not in the repo. |
| Evidence preservation – file-system artifacts | ⬜ To complete in lab | Procedure below. |
| Evidence preservation – basic memory dump | ⬜ To complete in lab | The module build failed earlier (DF1 R1); procedure below. |
| Containment playbook (VirtualBox isolation, traffic blocking, service shutdown) | ✅ Written / ⬜ not yet exercised | Section 3. |

## Evidence from my lab (real, linked)

- **Interface configuration, Wk5 Day1.** Each VM got Adapter 1 = NAT (updates) and Adapter 2 = Host-Only (VM-to-VM), giving Kali 192.168.78.3 and Ubuntu 192.168.78.5. [Week 5 Day 1](../Network_Lab/documents/home%20lab%203-month%20project%20week%205/Home%20lab%20Week%205%20day1.pdf)
- **Segmentation, Wk8–11.** OPNsense WAN em0 is on a NAT Network (10.0.2.4). LAN em1 is on internal network `intnet` (192.168.10.1/24) and DMZ em2 on internal network `dmz` (192.168.20.1/24). Kali is 192.168.10.10 (eth0) and Ubuntu is 192.168.20.10 (enp0s3). [Week 8 Day 1](../Network_Lab/documents/home%20lab%203-month%20project%20week%208/Home%20Lab%20Project%20Week%208,%20Day%201.pdf)
- **Firewall rules, Wk9 Day4.** Aliases: `KALI_ADMIN`, `UBUNTU_SRV`, `SRV_ALLOWED_PORTS` (22,80). LAN rules: pass TCP KALI_ADMIN → UBUNTU_SRV 22,80 (logged); pass ICMP echo; block LAN net → DMZ net (logged). The default allow-LAN rules are disabled and the WAN has no pass rules. [Week 9 Day 4](../Network_Lab/documents/home%20lab%203-month%20project%20week%209/Home%20Lab%20Project%20Week%209,%20Day%204.pdf)
- **DMZ egress, Wk10 Day3.** Pass DNS 53 to the DMZ address; block DMZ → LAN; block DMZ → This Firewall; pass TCP DMZ → !Private_Nets 80/443; and "Default deny DMZ outbound" (all block rules logged). [Week 10 Day 3](../Network_Lab/documents/home%20lab%203-month%20project%20week%2010/Home%20Lab%20Project%20Week%2010,%20Day%203.pdf)
- **Host firewall.** `sudo ufw allow from 192.168.78.0/24` fixed the silent drop (Wk5 Day1). In Wk10 Day1, with `sudo ufw default deny incoming` as an optional host layer, `nc -zv` tests showed that only 22, 80 and ICMP were allowed. [Week 10 Day 1](../Network_Lab/documents/home%20lab%203-month%20project%20week%2010/Home%20Lab%20Project%20Week%2010,%20Day%201%20new.pdf)
- **Blocking verified, Wk11 Day1.** I recorded that I "managed to block the ping from Kali / And the nmap too". Wireshark showed 192.168.10.10 → 192.168.20.10 ICMP, SYN to 443 and ACK to 80 all marked "(no response found!)". [Week 11 Day 1](../Network_Lab/documents/home%20lab%203-month%20project%20week%2011/Home%20Lab%20Project%20Week%2011,%20Day%201.pdf)
- **Traffic captures.** `sudo tcpdump -i any -A 'tcp port 23' -w telnet-capture.pcap` and Export Specified Packets (Wk5 Day4); `week6-day2-nmap-scan.pcapng` (Wk6 Day2). These were not hashed when captured. [Week 5 Day 4](../Network_Lab/documents/home%20lab%203-month%20project%20week%205/Home%20Lab%20Project%20Week%205,%20Day%204.pdf)

```mermaid
flowchart LR
  WAN["NAT Network<br/>OPNsense em0 10.0.2.4"] --- OPN{"OPNsense"}
  OPN --- LAN["intnet LAN 192.168.10.0/24<br/>Kali 192.168.10.10"]
  OPN --- DMZ["dmz 192.168.20.0/24<br/>Ubuntu 192.168.20.10"]
  QUAR["quarantine (internal net,<br/>no gateway) - for IR"] -.-> FOR["Forensic Kali<br/>(2nd adapter)"]
  LAN -- "pass TCP 22,80 + ICMP (logged)" --> DMZ
  DMZ -. "blocked (logged)" .-> LAN
```

## Deliverable

### 1. Network isolation procedures (current design)

| Control | Where | Setting (evidenced) |
|---|---|---|
| Interface separation | VirtualBox → VM → Settings → Network | OPNsense: Adapter 1 NAT Network (WAN), Adapter 2 Internal `intnet` (LAN), Adapter 3 Internal `dmz` (DMZ). Kali: Internal `intnet`. Ubuntu: Internal `dmz`. |
| Segmentation | OPNsense | LAN ↔ DMZ only via explicit rules; DMZ → LAN denied. |
| Least-privilege access | OPNsense aliases | Only `KALI_ADMIN` → `UBUNTU_SRV` on `SRV_ALLOWED_PORTS` (22,80). |
| Egress filtering | OPNsense DMZ | Web/DNS only; everything else denied and logged. |
| Host layer | ufw on Ubuntu | `default deny incoming`; allow only from the lab subnet. |

### 2. Evidence preservation procedure (to execute *before* containment changes where possible)

Order of volatility: **memory → network state → running processes → traffic → disk/file system**. Every artifact is hashed with SHA-256 **at the moment of capture**, and the hash goes onto the chain-of-custody form ([Rubric 4](Rubric_4_Digital_Evidence_Management.md#4-chain-of-custody-form)).

| Evidence | Tool and command (Kali → suspect Ubuntu 192.168.20.10) | Hash step |
|---|---|---|
| Snapshot of VM state (memory included) | On the Windows host: `VBoxManage snapshot "Ubuntu" take "IR-<INC>-pre-containment" --live` | Record the snapshot UUID (`VBoxManage snapshot "Ubuntu" list`). |
| Memory dump (LiME) | On the suspect: `sudo insmod lime-$(uname -r).ko "path=/mnt/evidence/<INC>_ubuntu_mem.lime format=lime"`. Alternative from the host: `VBoxManage debugvm "Ubuntu" dumpvmcore --filename=<INC>_ubuntu.elf` | `sha256sum <file> > <file>.sha256` |
| Live state | [`scripts/ir_live_collect.sh`](scripts/ir_live_collect.sh): `sudo ./ir_live_collect.sh <INC> /mnt/evidence` | Script writes `SHA256SUMS.txt` and prints the manifest hash. |
| Network traffic | On Kali or OPNsense: `sudo tcpdump -i eth0 -nn -s0 -w <INC>_$(date -u +%Y%m%dT%H%M%SZ).pcap host 192.168.20.10`. On OPNsense: *Interfaces → Diagnostics → Packet Capture* on em2, then download. | `sha256sum *.pcap` |
| File-system artifacts | `sudo find / -xdev -newermt "YYYY-MM-DD HH:MM" -type f -printf '%TY-%Tm-%Td %TT %u %m %s %p\n' 2>/dev/null > <INC>_recent_files.txt`; `sudo stat /etc/passwd /etc/shadow /etc/sudoers ~/.ssh/authorized_keys`; `sudo tar --xattrs --acls -czpf <INC>_artifacts.tgz /var/log /etc/passwd /etc/group /etc/sudoers* /etc/ssh /home/*/.bash_history /home/*/.ssh /etc/cron* /tmp /var/tmp` | `sha256sum <INC>_artifacts.tgz > <INC>_artifacts.tgz.sha256` |
| Disk image | Power off, then on the host: `VBoxManage clonemedium disk "<path>\Ubuntu.vdi" "E:\evidence\<INC>_ubuntu.vdi"` (or `dc3dd` from a forensic boot; see R4) | `Get-FileHash -Algorithm SHA256` (host) |
| Firewall logs | OPNsense *Firewall → Log Files → Live View*, export; *System → Configuration → Backups → Download* | `sha256sum` |

`/mnt/evidence` is a separate virtual disk or USB device attached only for evidence collection. I do not write to the suspect's own filesystem unless there is no other option, and if I have to, I write that down.

### 3. Containment playbook

```mermaid
flowchart TD
  S[Alert validated<br/>SEV1/SEV2] --> P[Preserve: snapshot --live<br/>+ memory + live collect]
  P --> D{Attacker source<br/>inside lab?}
  D -->|yes| B1[Block source at OPNsense<br/>+ ufw deny]
  D -->|no / unknown| B2[Isolate suspect VM]
  B1 --> I[Isolate suspect VM<br/>link off / quarantine net]
  B2 --> I
  I --> SV[Stop abused services]
  SV --> V[Verify containment<br/>ping / nc / nmap from Kali]
  V --> L[Log actions in tracker<br/>-> eradication & recovery R6]
```

**Step 0 – Prepare (before any change).** Record the time (UTC) and open an incident in [`incident_tracker.csv`](incident_tracker.csv). Take a live snapshot:

```powershell
# Windows host (PowerShell). VBoxManage is in "C:\Program Files\Oracle\VirtualBox"
& "C:\Program Files\Oracle\VirtualBox\VBoxManage.exe" snapshot "Ubuntu" take "IR-INC-xxxx-pre" --live --description "before containment"
```

**Step 1 – Host isolation in VirtualBox (choose the least disruptive option that works):**

| Level | Action | Command (Windows host) | Effect |
|---|---|---|---|
| 1 – Cable pull | Virtual link down; the VM keeps running and memory stays intact | `VBoxManage controlvm "Ubuntu" setlinkstate1 off` | The NIC loses link instantly; reversible with `on`. |
| 2 – Quarantine network | Move the NIC to an isolated internal network so a forensic Kali can still reach it | `VBoxManage controlvm "Ubuntu" nic1 intnet quarantine` | Only VMs on `quarantine` can talk to it. Give the forensic Kali a 2nd adapter there (static 10.99.99.2/24 and Ubuntu 10.99.99.1/24 by console). |
| 3 – Detach | Adapter set to *Not attached* (VM powered off) | `VBoxManage modifyvm "Ubuntu" --nic1 null` | Full isolation for rebuild or imaging. |
| 3b – Pause | Freeze CPU (keeps memory for a later dump) | `VBoxManage controlvm "Ubuntu" pause` | Stops all activity; `resume` to continue. |

**Step 2 – Network traffic blocking:**

```text
OPNsense (GUI): Firewall > Aliases > + "IR_BLOCKLIST" (Host(s)) = <attacker IP>
Firewall > Rules > LAN and DMZ > + at TOP:
  Action Block | Interface LAN/DMZ | Source IR_BLOCKLIST | Destination any | Log ✔ | Description "IR <INC> block"
Apply changes. Then Firewall > Diagnostics > States > filter <attacker IP> > Kill states (existing sessions).
```

```bash
# Host layer on Ubuntu (by console if the network is already isolated)
sudo ufw insert 1 deny from <attacker-ip> to any
sudo ufw status numbered
# For an outbound C2 address seen in ss -antp:
sudo ufw insert 1 deny out to <c2-ip>
```

**Step 3 – Service shutdown (only services involved in the incident; record each one):**

```bash
systemctl list-units --type=service --state=running        # before (also in ir_live_collect output)
sudo systemctl stop vsftpd && sudo systemctl disable vsftpd           # FTP (cleartext, Wk5 CT-02)
sudo systemctl stop inetd 2>/dev/null; sudo systemctl disable inetd    # telnet via openbsd-inetd (Wk5 CT-01)
sudo systemctl stop ssh && sudo systemctl disable ssh                  # ONLY if SSH is the attack vector and console access exists
sudo systemctl stop apache2                                           # web (HTTP Basic, Wk5 CT-03)
sudo ss -tulpn                                                         # confirm the ports are closed
```

Account containment: `sudo passwd -l <user>`, `sudo usermod -s /usr/sbin/nologin <user>`, remove keys added to `~/.ssh/authorized_keys` (after copying them as evidence), and `sudo pkill -KILL -u <user>` once the live data is collected.

**Step 4 – Verify containment (from Kali 192.168.10.10):**

| Test | Expected | Result |
|---|---|---|
| `ping -c 3 192.168.20.10` | 100% loss (isolated) | |
| `nc -zv 192.168.20.10 22 80` | timeout | |
| `sudo nmap -sS -Pn -p 21,22,23,80 192.168.20.10` | filtered | |
| OPNsense live log shows "IR <INC> block" hits | yes | |

## To complete in the lab

| Step | Action | Result (fill in) | Screenshot |
|---|---|---|---|
| 1 | Create the `quarantine` internal network; run Level 1 and Level 2 isolation on Ubuntu | | `[ ] R3_vbox_linkstate_off.png`, `[ ] R3_vbox_quarantine_nic.png` |
| 2 | Add the `IR_BLOCKLIST` rule in OPNsense and test it | | `[ ] R3_opnsense_ir_block.png` |
| 3 | `ufw insert 1 deny from ...` on Ubuntu | | `[ ] R3_ufw_deny.png` |
| 4 | Stop/disable a test service (vsftpd) and show `ss -tulpn` before and after | | `[ ] R3_service_shutdown.png` |
| 5 | tcpdump capture + `sha256sum` | | `[ ] R3_pcap_hash.png` |
| 6 | File-system artifact tarball + `sha256sum` | | `[ ] R3_fs_artifacts_hash.png` |
| 7 | Memory dump (LiME or `dumpvmcore`) + `sha256sum` | | `[ ] R3_memdump_hash.png` |
| 8 | Containment verification tests (Step 4 table) | | `[ ] R3_containment_verified.png` |

## Sources

- [Week 5 Day 1](../Network_Lab/documents/home%20lab%203-month%20project%20week%205/Home%20lab%20Week%205%20day1.pdf), [Week 5 Day 4](../Network_Lab/documents/home%20lab%203-month%20project%20week%205/Home%20Lab%20Project%20Week%205,%20Day%204.pdf)
- [Week 8 Day 1](../Network_Lab/documents/home%20lab%203-month%20project%20week%208/Home%20Lab%20Project%20Week%208,%20Day%201.pdf), [Week 9 Day 4](../Network_Lab/documents/home%20lab%203-month%20project%20week%209/Home%20Lab%20Project%20Week%209,%20Day%204.pdf), [Week 10 Day 1](../Network_Lab/documents/home%20lab%203-month%20project%20week%2010/Home%20Lab%20Project%20Week%2010,%20Day%201%20new.pdf), [Week 10 Day 3](../Network_Lab/documents/home%20lab%203-month%20project%20week%2010/Home%20Lab%20Project%20Week%2010,%20Day%203.pdf), [Week 11 Day 1](../Network_Lab/documents/home%20lab%203-month%20project%20week%2011/Home%20Lab%20Project%20Week%2011,%20Day%201.pdf)
- [Digital Forensics 1 Rubric 1](../digital_forensics_1/Digital%20Forensics%201%20Rubric%201.pdf)
- [NetSec1 IR diagram](../Claude%20outputs/NetSec1_Incident_Response_Diagram.svg)
- VirtualBox manual (VBoxManage controlvm/modifyvm/snapshot/debugvm); NIST SP 800-61r2 §3.3; RFC 3227 (order of volatility).
