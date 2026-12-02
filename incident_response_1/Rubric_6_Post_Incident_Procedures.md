# Rubric 6 – Post-Incident Procedures

[← Back to course README](README.md)

## Rubric requirement (verbatim)

> Post-Incident Procedures: system recovery procedures for VirtualBox environment restoration, OS system recovery, and network configuration recovery. Root cause analysis with event timeline, contributing factors, and technical findings. Recovery validation checklist with testing procedures, created and implemented. IR process improvement recommendations based on lessons learned.

## Status summary

| Sub-requirement | Status | Notes |
|---|---|---|
| VirtualBox environment restoration procedure | 🟡 Written; backups partly evidenced | Baselines saved in Wk4 (UTM). The Wk12 Day1 checklist covers OPNsense XML and OVA export. A restore has never been tested. |
| OS system recovery | ✅ Written / ⬜ not exercised | Section 1.3. |
| Network configuration recovery | 🟡 Written; the real Wk5 Day1 recovery is evidenced | Netplan / interfaces / OPNsense XML restore. |
| Root cause analysis (timeline, contributing factors, technical findings) | ✅ Real event | Wk5 Day1 connectivity failure caused by ufw silently dropping. |
| Recovery validation checklist **created** | ✅ Written | Section 3. |
| Recovery validation checklist **implemented** | ⬜ To complete in lab | Result columns are blank. |
| Process improvement recommendations | ✅ Written | Based on Wk12 Day3 lessons and this course. |

## Evidence from my lab (real, linked)

- **Wk5 Day1 connectivity incident and recovery.** Nmap reported all 1000 ports, then all 65,535 ports, as filtered (990 no-response, 10 host-unreach on the top-1000 scan), even though Ubuntu was up. On Ubuntu, `sudo ss -tulpn` showed sshd on 0.0.0.0:22 and `sudo ufw status` showed ufw active. I documented two root causes: (1) single-NAT adapters gave the VMs no shared network, and (2) ufw silently dropped packets, which looked like timeouts. Fixes: NAT + Host-Only adapters (Kali 192.168.78.3, Ubuntu 192.168.78.5) and `sudo ufw allow from 192.168.78.0/24`. Verification: `ping -c 4 192.168.78.5` and `nmap -p 21 192.168.78.5`. [Week 5 Day 1](../Network_Lab/documents/home%20lab%203-month%20project%20week%205/Home%20lab%20Week%205%20day1.pdf)
- **Wk5 root cause for the cleartext findings:** the protocols themselves do not encrypt (CT-01…03). [Week 5 Day 4](../Network_Lab/documents/home%20lab%203-month%20project%20week%205/Home%20Lab%20Project%20Week%205,%20Day%204.pdf)
- **Baselines.** UTM has no snapshots, so I saved the copies "Kali Linux -- Week 4 Baseline" and "Ubuntu -- Week 4 Baseline". [Week 4 Day 1](../Network_Lab/documents/home%20lab%203-month%20project%20week%204/home%20lab%20project%20week%204%20day%20%201.pdf)
- **Backup checklist.** OPNsense *System → Configuration → Backups → Download* (XML) and VirtualBox *Export Appliance* (OVA 2.0). I wrote "Do not just rely on the VM snapshot; export the actual XML configuration file." [Week 12 Day 1](../Network_Lab/documents/home%20lab%203-month%20project%20week%2012/Home%20Lab%20Project%20Week%2012,%20Day%201.pdf)
- **Lessons learned and limitations.** Snapshot dependency; RAM limits prevented a SIEM; roadmap Phase 1 is Wazuh/Sysmon plus Suricata. [Week 12 Day 3](../Network_Lab/documents/home%20lab%203-month%20project%20week%2012/Home%20Lab%20Project%20Week%2012,%20Day%203.pdf). Further lessons from my AI-integration doc: "A firewall only filters what crosses it" and "NAT networking hides hosts from nmap -sn". [AI Integration doc](../learning/_Documentation%20of%20AI%20Integration%20in%20the%20Home%20Lab.pdf)

## Deliverable

### 1. Recovery procedures

```mermaid
flowchart TD
  A[Incident closed for eradication] --> B{Integrity of VM trusted?}
  B -->|No / unknown| C[Restore known-good snapshot<br/>or re-import OVA]
  B -->|Yes, config issue only| D[Targeted config recovery]
  C --> E[Re-apply network config<br/>+ OPNsense XML]
  D --> E
  E --> F[Patch + harden<br/>rotate credentials]
  F --> G[Recovery validation checklist]
  G -->|all pass| H[Return to service + monitor 7 days]
  G -->|fail| D
```

#### 1.1 VirtualBox environment restoration (Windows host, PowerShell)

```powershell
$VB = "C:\Program Files\Oracle\VirtualBox\VBoxManage.exe"
& $VB list vms
& $VB snapshot "Ubuntu" list --details                    # find the last known-good snapshot
& $VB controlvm "Ubuntu" poweroff                           # snapshot restore requires the VM off
& $VB snapshot "Ubuntu" restore "Baseline-clean"            # name as listed
& $VB startvm "Ubuntu" --type headless

# Full rebuild from a gold image (if snapshots are suspect or missing)
& $VB import "E:\lab-backups\Ubuntu-gold.ova" --vsys 0 --vmname "Ubuntu-restored"
& $VB modifyvm "Ubuntu-restored" --nic1 intnet --intnet1 dmz   # re-attach to the DMZ
```

Preparation (to do once): take snapshots named `Baseline-clean` for Kali, Ubuntu and OPNsense, and export OVAs (*File → Export Appliance → OVF 2.0*), saving them with a SHA-256 hash (`Get-FileHash`).

#### 1.2 Network configuration recovery

| Component | Recovery |
|---|---|
| **OPNsense** | Console option 8 (shell) or the GUI: *System → Configuration → Backups → Restore*, upload the last XML, *Restore configuration* → reboot. If the GUI is unreachable: console option **1** (assign interfaces: em0 WAN, em1 LAN, em2 DMZ) and option **2** (set LAN 192.168.10.1/24), then restore the XML. |
| **VirtualBox adapters** | OPNsense: NIC1 NAT Network, NIC2 Internal `intnet`, NIC3 Internal `dmz`. Kali: Internal `intnet`. Ubuntu: Internal `dmz`. Set with `VBoxManage modifyvm "<VM>" --nicN intnet --intnetN <name>` (VM off). |
| **Ubuntu (netplan)** | `/etc/netplan/01-lab.yaml` → `network: {version: 2, ethernets: {enp0s3: {addresses: [192.168.20.10/24], routes: [{to: default, via: 192.168.20.1}], nameservers: {addresses: [192.168.20.1]}}}}` → `sudo netplan try` (auto-reverts after 120 s if I lose access) → `sudo netplan apply`. |
| **Kali (ifupdown or NetworkManager)** | `/etc/network/interfaces`: `auto eth0` / `iface eth0 inet static` / `address 192.168.10.10/24` / `gateway 192.168.10.1`, then `sudo systemctl restart networking`. Or `nmcli con mod "Wired connection 1" ipv4.method manual ipv4.addresses 192.168.10.10/24 ipv4.gateway 192.168.10.1 && nmcli con up "Wired connection 1"`. |
| **ufw (Ubuntu)** | `sudo ufw reset` → `sudo ufw default deny incoming` → `sudo ufw allow from 192.168.10.10 to any port 22,80 proto tcp` → `sudo ufw enable` → `sudo ufw status verbose`. Keep a copy: `sudo cp /etc/ufw/user.rules ~/ufw-user.rules.bak`. |

#### 1.3 OS system recovery

1. **Decide: rebuild vs clean.** If root compromise is confirmed (or cannot be ruled out), rebuild from the OVA or snapshot. Do not "clean" a rooted system.
2. **Patch:** `sudo apt update && sudo apt full-upgrade -y`, then reboot.
3. **Credentials:** rotate all local passwords (`sudo passwd <user>`), regenerate SSH host keys if compromised (`sudo rm /etc/ssh/ssh_host_* && sudo dpkg-reconfigure openssh-server`), and replace `authorized_keys`.
4. **Services:** re-enable only the required services (Ubuntu: ssh and apache2). Telnet/FTP stay disabled (Wk5 findings).
5. **Logging:** confirm rsyslog/journald and the Wazuh agent are running.
6. **Run the validation checklist** (section 3).

### 2. Root cause analysis – Wk5 Day1 "target unreachable / all ports filtered"

**Event timeline (sequence as documented; the document gives no clock times):**

| # | Step | Observation |
|---|---|---|
| 1 | Plan: prepare Kali → Ubuntu for FTP/HTTP traffic generation | Needed services 21/80 on Ubuntu |
| 2 | Initial connectivity check | VMs on separate NATs; pings between VMs initially failed |
| 3 | Network fix (stage 1) | Adapter 1 NAT + Adapter 2 Host-Only; Kali 192.168.78.3, Ubuntu 192.168.78.5; ping OK |
| 4 | `nmap -sV` | "Host seems down"; retried with `-Pn` |
| 5 | `nmap -Pn -sV` (top 1000) | 990 filtered (no-response) + 10 filtered (host-unreach) |
| 6 | `nmap -Pn -p- --min-rate 1000` | 65,525 no-response + 10 host-unreach: everything filtered |
| 7 | On Ubuntu: `sudo ss -tulpn` | sshd listening on 0.0.0.0:22, so the service was up |
| 8 | On Ubuntu: `sudo ufw status` | ufw **active**, dropping silently |
| 9 | Fix (stage 2): `sudo ufw allow from 192.168.78.0/24` | Lab subnet allowed |
| 10 | Verify: `ping -c 4 192.168.78.5`, `nmap -p 21 192.168.78.5` | Connectivity restored |

> Note: the Wk5 Day1 document shows the scan commands against the old UTM address 192.168.64.3 and the fix on the VirtualBox subnet 192.168.78.0/24. I have ordered the steps the way the document's own root-cause section describes them (network first, then firewall). This mismatch is itself finding F4.

**5 Whys:**

1. *Why could Kali not reach any service on Ubuntu?* Every TCP probe timed out, so Nmap marked all ports filtered.
2. *Why did the probes time out?* Ubuntu's host firewall (ufw) was active with a default-deny inbound policy and **dropped** the packets instead of rejecting them.
3. *Why was ufw blocking lab traffic?* No allow rule existed for the lab subnet. The firewall state had not been checked or documented when the VM was prepared.
4. *Why was it not checked first?* Troubleshooting started from the attacker side (Nmap) and the network layer, and a successful ping made the host look reachable. ufw allows ICMP, so ping "worked" while TCP was blocked.
5. *Why was there no baseline to compare against?* There was no documented host-firewall baseline or connectivity test for the VMs, and the network had just been changed (single NAT → NAT + Host-Only).

**Root cause:** an undocumented host-firewall state (ufw active, default deny, drop) on the target. A network change and a misleading positive ping test made it worse.

**Fishbone (contributing factors):**

```mermaid
flowchart LR
  subgraph Config
    C1[ufw active, default deny]
    C2[DROP not REJECT -> timeouts]
  end
  subgraph Network
    N1[Single NAT per VM, no shared segment]
    N2[IP plan changed 64.x -> 78.x]
  end
  subgraph Process
    P1[No pre-test connectivity checklist]
    P2[No host-firewall baseline documented]
  end
  subgraph Tools
    T1[Ping succeeds while TCP blocked]
    T2[nmap host-discovery fails -> -Pn needed]
  end
  C1 --> E((All ports filtered /<br/>services unreachable))
  C2 --> E
  N1 --> E
  N2 --> E
  P1 --> E
  P2 --> E
  T1 --> E
  T2 --> E
```

**Technical findings:**

| # | Finding | Evidence |
|---|---|---|
| F1 | A "filtered" state on every port with the host up points to a host or network firewall, not to missing services. | Nmap `-Pn -p-` result plus `ss -tulpn` showing sshd listening |
| F2 | DROP rules produce timeouts, which slow troubleshooting and hide the cause. REJECT would have shown up as "closed" or "refused". | Wk5 Day1 analysis |
| F3 | ICMP reachability does not prove TCP reachability. | Ping OK while TCP was filtered |
| F4 | The IP plan changed between environments (UTM 192.168.64.0/24 → VirtualBox 192.168.78.0/24 → OPNsense 192.168.10/20.0/24). Some documents mix them, which complicates incident timelines. | Wk5 Day1 itself starts with 64.x and ends with 78.x |
| F5 | The fix (`allow from 192.168.78.0/24`) is broad. In the OPNsense design it was later narrowed to Kali → Ubuntu on 22/80 only. | Wk9 Day4, Wk10 Day1 |

### 3. Recovery validation checklist (with testing procedures)

Run from Kali 192.168.10.10 unless stated otherwise. The *Result* and *Date/initials* columns are blank because this checklist has not yet been run after a recovery.

| # | Check | Test procedure | Expected | Result (Pass/Fail) | Date / initials |
|---|---|---|---|---|---|
| 1 | VM restored from correct snapshot / OVA | `VBoxManage snapshot "Ubuntu" list` / `showvminfo` | Current state = `Baseline-clean` | | |
| 2 | Adapters on the correct networks | `VBoxManage showvminfo "Ubuntu" \| findstr NIC` | NIC1 Internal `dmz` | | |
| 3 | Ubuntu IP / route | `ip a show enp0s3`, `ip route` | 192.168.20.10/24, default via 192.168.20.1 | | |
| 4 | Kali IP / route | `ip a show eth0` | 192.168.10.10/24 | | |
| 5 | OPNsense config restored | GUI *Firewall → Rules → LAN/DMZ*; *Aliases* | KALI_ADMIN, UBUNTU_SRV, SRV_ALLOWED_PORTS present; rules match Wk9/Wk10 | | |
| 6 | ICMP allowed (per policy) | `ping -c 3 192.168.20.10` | 0% loss | | |
| 7 | Allowed services reachable | `nc -zv 192.168.20.10 22` and `nc -zv 192.168.20.10 80` | succeeded | | |
| 8 | Everything else blocked | `sudo nmap -sS -Pn 192.168.20.10` | only 22, 80 open; others filtered | | |
| 9 | Cleartext services gone | `nc -zv 192.168.20.10 21 23` | fail | | |
| 10 | DMZ → LAN blocked | from Ubuntu: `nc -zv -w 3 192.168.10.10 22` | timeout; OPNsense log shows block | | |
| 11 | Host firewall correct | Ubuntu: `sudo ufw status verbose` | default deny incoming; allow from 192.168.10.10 to 22,80 | | |
| 12 | Patched | `apt list --upgradable` | empty | | |
| 13 | No rogue accounts / keys | `awk -F: '$3>=1000' /etc/passwd`, `cat ~/.ssh/authorized_keys` | only expected users and keys | | |
| 14 | Logging / monitoring live | `systemctl is-active rsyslog wazuh-agent`; agent Active in the dashboard | active | | |
| 15 | Clean log triage | `sudo python3 tools/logsentinel/logsentinel.py --hours 24 --offline` | no high/critical findings | | |
| 16 | Monitoring period | Review alerts daily for 7 days | no recurrence | | |

### 4. IR process improvement recommendations (from lessons learned)

| # | Lesson (source) | Recommendation | Priority |
|---|---|---|---|
| 1 | No SIEM, so detection depended on me watching Wireshark (Wk12 Day3; R2) | **Deploy Wazuh** (R1 build sequence) with agents on Kali, Ubuntu and macOS, plus OPNsense syslog. Free RAM by running only the needed VMs. | High |
| 2 | Captures (`telnet-capture.pcap`, `week6-day2-nmap-scan.pcapng`) were never hashed | **Hash at capture**: `sha256sum` immediately and log it on the custody form; `ir_live_collect.sh` does this automatically. | High |
| 3 | IP plans changed (64.x → 78.x → 10/20.x); some docs mix them (AI-integration doc self-review) | **One authoritative IP plan** page in the repo; every IR document states which environment it applies to. | Medium |
| 4 | Snapshot dependency; UTM had none (Wk4 Day1, Wk12 Day3) | **Snapshot before every test and every containment action** (`snapshot take --live`); keep a monthly OVA plus OPNsense XML. | High |
| 5 | Several course documents are guides with placeholders rather than executed work | **Document executed vs planned** explicitly (✅/🟡/⬜) and keep raw outputs and screenshots with each document. | High |
| 6 | ufw DROP hid the cause (this RCA) | Add a **pre-test connectivity checklist** (section 3, rows 3–11) and record the firewall baseline (`ufw status verbose`, OPNsense XML) for every VM. | Medium |
| 7 | "AI – verify" findings could be mistaken for verdicts (INC-2026-003) | Close incidents only on command evidence; keep AI output as advisory. | Medium |
| 8 | Encoded PowerShell could not be fully triaged (INC-2026-002) | Add **Sysmon** (process creation with parent and command line) on the host, and export `.evtx` at detection time. | Medium |

## To complete in the lab

| Step | Action | Screenshot |
|---|---|---|
| 1 | Create `Baseline-clean` snapshots for OPNsense, Kali and Ubuntu; export an OVA + hash | `[ ] R6_snapshots_list.png`, `[ ] R6_ova_hash.png` |
| 2 | Download the OPNsense XML backup and hash it | `[ ] R6_opnsense_backup.png` |
| 3 | Simulate a break (e.g. change Ubuntu's IP or enable a wrong ufw rule), then restore from the snapshot or the procedures above | `[ ] R6_restore_snapshot.png` |
| 4 | Run the full recovery validation checklist and fill in the Result column | `[ ] R6_validation_nc_nmap.png` |
| 5 | Run LogSentinel inside Ubuntu (`--offline`) and confirm a clean report | `[ ] R6_logsentinel_clean.png` |

## Sources

- [Week 4 Day 1 – baselines](../Network_Lab/documents/home%20lab%203-month%20project%20week%204/home%20lab%20project%20week%204%20day%20%201.pdf)
- [Week 5 Day 1 – connectivity RCA source](../Network_Lab/documents/home%20lab%203-month%20project%20week%205/Home%20lab%20Week%205%20day1.pdf), [Week 5 Day 4](../Network_Lab/documents/home%20lab%203-month%20project%20week%205/Home%20Lab%20Project%20Week%205,%20Day%204.pdf)
- [Week 9 Day 4](../Network_Lab/documents/home%20lab%203-month%20project%20week%209/Home%20Lab%20Project%20Week%209,%20Day%204.pdf), [Week 10 Day 1](../Network_Lab/documents/home%20lab%203-month%20project%20week%2010/Home%20Lab%20Project%20Week%2010,%20Day%201%20new.pdf)
- [Week 12 Day 1 – backups](../Network_Lab/documents/home%20lab%203-month%20project%20week%2012/Home%20Lab%20Project%20Week%2012,%20Day%201.pdf), [Week 12 Day 3 – lessons learned](../Network_Lab/documents/home%20lab%203-month%20project%20week%2012/Home%20Lab%20Project%20Week%2012,%20Day%203.pdf)
- [AI Integration in the Home Lab](../learning/_Documentation%20of%20AI%20Integration%20in%20the%20Home%20Lab.pdf)
- VirtualBox manual (VBoxManage snapshot/import/modifyvm); OPNsense docs (configuration backups); NIST SP 800-61r2 §3.4 (post-incident activity).
