# Rubric 4 – Digital Evidence Management

[← Back to course README](README.md)

## Rubric requirement (verbatim)

> Digital Evidence Management: live data collection showing system state capture, running process information, and network connection data. Basic memory analysis using Volatility. Disk acquisition using imaging tools with proper procedures. Chain of custody for all collected evidence. Timeline creation incorporating both macOS and Parrot OS logs.

## Status summary

| Sub-requirement | Status | Notes |
|---|---|---|
| Live data collection: system state, processes, network connections | 🟡 Partial | Real single commands: `sudo ss -tulpn` and `sudo ufw status` on Ubuntu (Wk5 Day1); `uname -a` and `ip addr`/`ip route` are listed in my Wk4 Day2 Linux CLI notes. A full collection script is written: [`scripts/ir_live_collect.sh`](scripts/ir_live_collect.sh). It has not been run yet. |
| Basic memory analysis with Volatility | ⬜ To complete in lab | Never run. The earlier acquisition-module build failed (DF1 R1). |
| Disk acquisition with imaging tools + proper procedure | ⬜ To complete in lab | Procedure written (section 3). |
| Chain of custody for all evidence | 🟡 Form written; nothing filled | No hashes from earlier captures were recorded. The form is blank on purpose. |
| Timeline incorporating macOS + Kali logs | ⬜ To complete in lab | Method and template written (section 5). |

## Evidence from my lab (real, linked)

- **Wk5 Day1.** On the Ubuntu target I ran `sudo ss -tulpn`, which showed sshd listening on 0.0.0.0:22. `sudo ufw status` then confirmed ufw was active. That told me why Nmap showed "filtered": a local firewall was dropping traffic. This was live network-state collection used to diagnose an issue. [Week 5 Day 1](../Network_Lab/documents/home%20lab%203-month%20project%20week%205/Home%20lab%20Week%205%20day1.pdf)
- **Wk4 Day2.** My Linux CLI notes list the system-identification commands `whoami`, `hostname`, `uname -a`, `ip addr` and `ip route`. They are documented as a command reference, so I count them as preparation, not as a collected-evidence run. [Week 4 Day 2](../Network_Lab/documents/home%20lab%203-month%20project%20week%204/Home%20Lab%20Project%20Week%204%20Day%202.pdf)
- **DF1 Rubric 1.** The acquisition-module build on Kali failed with `/lib/modules/6.19.14+kali-amd64/build: No such file or directory`. The fix is `sudo apt install linux-headers-$(uname -r) -y`, then `make clean`, `make` and `ls -l *.ko`. A successful dump is not evidenced. [Digital Forensics 1 Rubric 1](../digital_forensics_1/Digital%20Forensics%201%20Rubric%201.pdf)

## Deliverable

### 1. Live data collection – `ir_live_collect.sh`

File: [`scripts/ir_live_collect.sh`](scripts/ir_live_collect.sh). It runs read-only commands, follows the order of volatility, and hashes every output.

| Category | Commands captured | Output file |
|---|---|---|
| Time reference | `date`, `date -u`, `timedatectl` | `00_date.txt` |
| Network connections | `ss -antp`, `ss -tulpn`, `lsof -i -n -P`, `ip a`, `ip route`, `ip neigh`, resolv.conf | `10_`–`16_` |
| Running processes | `ps auxf`, `ps -eo pid,ppid,user,lstart,etime,stat,cmd`, `/proc/*/exe` links, deleted executables | `20_`–`23_` |
| Users / sessions | `who -a`, `w`, `last -F`, `lastb` | `30_`–`33_` |
| System state | `uname -a`, os-release, `uptime`, running services, `lsmod`, mounts/df | `40_`–`45_` |
| Firewall | `ufw status verbose`, `nft list ruleset`, `iptables -S` | `50_`–`52_` |
| Persistence | cron, systemd timers, accounts with shells, `/tmp` listing | `60_`–`63_` |
| Logs | `journalctl -n 500`, ssh unit, sudo, auth.log tail | `70_`–`73_` |
| Integrity | `sha256sum *.txt > SHA256SUMS.txt`, manifest hash printed | `SHA256SUMS.txt` |

Run it (copy the script in on a separate evidence disk or USB rather than downloading it on the suspect):

```bash
sudo mkdir -p /mnt/evidence && sudo mount /dev/sdb1 /mnt/evidence     # evidence disk attached in VirtualBox
sudo bash /mnt/evidence/ir_live_collect.sh INC-2026-004 /mnt/evidence
```

### 2. Memory acquisition and basic Volatility 3 analysis

**Acquire** (two options; preparation is in [Rubric 1 §6](Rubric_1_IR_Environment_Setup.md#6-volatility-3--lime-on-kali)):

```bash
# Option A - inside the guest with LiME (module built for the SAME kernel)
sudo insmod ./lime-$(uname -r).ko "path=/mnt/evidence/INC_ubuntu_mem.lime format=lime"
sudo rmmod lime
sha256sum /mnt/evidence/INC_ubuntu_mem.lime | tee /mnt/evidence/INC_ubuntu_mem.lime.sha256
```

```powershell
# Option B - from the Windows host, no code loaded into the guest (ELF core)
& "C:\Program Files\Oracle\VirtualBox\VBoxManage.exe" debugvm "Ubuntu" dumpvmcore --filename="E:\evidence\INC_ubuntu.elf"
Get-FileHash -Algorithm SHA256 "E:\evidence\INC_ubuntu.elf"
```

**Analyse** (on Kali, with the ISF symbol file for the suspect's exact kernel in `~/vol-symbols/linux/`):

| Plugin | Command | What I look for |
|---|---|---|
| Banner / kernel match | `vol -f mem.lime banners.Banners` | Kernel version must match the ISF symbol file |
| Process list | `vol -s ~/vol-symbols -f mem.lime linux.pslist` | Unknown processes, odd parent/child pairs |
| Process tree | `vol -s ~/vol-symbols -f mem.lime linux.pstree` | Shells spawned by services (e.g. `vsftpd → sh`) |
| Bash history in memory | `vol -s ~/vol-symbols -f mem.lime linux.bash` | Commands the attacker typed, even if `.bash_history` was wiped |
| Sockets | `vol -s ~/vol-symbols -f mem.lime linux.sockstat` | Connections to the attacker IP, listeners on odd ports |
| Command lines | `vol -s ~/vol-symbols -f mem.lime linux.psaux` | Full arguments |
| Kernel modules | `vol -s ~/vol-symbols -f mem.lime linux.lsmod` | Unexpected modules (rootkits) |
| Malfind | `vol -s ~/vol-symbols -f mem.lime linux.malfind` | Injected executable memory |

Save each output with `| tee vol_<plugin>.txt` and hash it. Cross-check `linux.pslist` and `linux.sockstat` against the live `20_ps_tree.txt` and `10_ss_established.txt` from the collection script. A process that shows up in memory but not in live `ps` suggests a rootkit.

### 3. Disk acquisition procedure

| Step | Action |
|---|---|
| 1 | Document the VM (name, UUID `VBoxManage showvminfo "Ubuntu"`, disk path, size) on the custody form. |
| 2 | Take the memory and live data **first** (sections 1–2), then power off: `VBoxManage controlvm "Ubuntu" poweroff`. Pulling the plug keeps the disk unchanged; a clean shutdown changes logs. Record which one I chose. |
| 3 | **Method A – hypervisor copy (fastest):** `VBoxManage clonemedium disk "C:\...\Ubuntu.vdi" "E:\evidence\INC_ubuntu.vdi"` and also `--format RAW` to make a dd-style `INC_ubuntu.img`. Hash the source and the copy with `Get-FileHash -Algorithm SHA256`. |
| 4 | **Method B – forensic boot (classic dd procedure):** attach the suspect VDI **read-only/immutable** to a forensic Kali VM (`VBoxManage storageattach "Kali-Forensic" --storagectl "SATA" --port 1 --type hdd --medium "<suspect.vdi>" --mtype immutable`). Boot Kali in *forensic mode* (no automount). |
| 5 | Identify the device: `lsblk -o NAME,SIZE,MODEL,RO`, then set it read-only: `sudo blockdev --setro /dev/sdb`. |
| 6 | Image with hashing: `sudo dc3dd if=/dev/sdb hof=/mnt/evidence/INC_ubuntu.dd hash=sha256 log=/mnt/evidence/INC_ubuntu.dc3dd.log`. Alternatives: `sudo dcfldd if=/dev/sdb of=... hash=sha256 hashlog=...`, or `sudo dd if=/dev/sdb of=... bs=4M conv=noerror,sync status=progress` followed by `sha256sum`. |
| 7 | Verify: `sudo sha256sum /dev/sdb` must equal `sha256sum INC_ubuntu.dd`. Record both on the custody form. |
| 8 | Work only on a **copy** of the image (`cp`, then re-hash). Mount it read-only for review: `sudo mount -o ro,loop,noexec,offset=$((2048*512)) INC_ubuntu.dd /mnt/case` (offset from `mmls`/`fdisk -l`). |

### 4. Chain-of-custody form

Use one row per item, and add a transfer row each time the item changes hands or location. This form is blank on purpose: I have not collected any evidence under custody yet.

**Case header:** Case/Incident ID: ______ · Examiner: Mostafa Hirch · Date opened (UTC): ______ · Lab: VirtualBox on Windows 11 host

| Item # | Description (file / device) | Source host + IP | Collected (UTC) | Collected by | Tool + version | SHA-256 at collection | Storage location | Notes |
|---|---|---|---|---|---|---|---|---|
| E-01 | Live response output (`<INC>_<host>_<ts>/`) | | | | ir_live_collect.sh | (manifest hash) | | |
| E-02 | Memory image (`.lime` / `.elf`) | | | | LiME / VBoxManage | | | |
| E-03 | Network capture (`.pcap`) | | | | tcpdump / Wireshark | | | |
| E-04 | File-system artifacts (`.tgz`) | | | | tar | | | |
| E-05 | Disk image (`.dd` / `.vdi`) | | | | dc3dd / VBoxManage | | | |
| E-06 | Wazuh alert export / OPNsense logs | | | | Wazuh dashboard / OPNsense | | | |

**Transfer log:**

| Item # | Date/time (UTC) | Released by | Received by | Purpose | Hash re-verified (Y/N + value matches) | Signature |
|---|---|---|---|---|---|---|
| | | | | | | |

Rules: hash at capture → hash at every transfer → hash before analysis. Analyse copies only. Store originals on a read-only/archival drive. Any mismatch is written down and explained.

### 5. Combined macOS + Kali timeline

```mermaid
flowchart LR
  M["macOS<br/>log show --start/--end"] --> N["Normalise to UTC CSV<br/>time,host,source,event"]
  K["Kali / Ubuntu<br/>journalctl --since/--until -o short-iso"] --> N
  W["Wazuh alerts.json<br/>(timestamp field)"] --> N
  O["OPNsense filterlog"] --> N
  N --> S["sort -t, -k1,1"] --> T["timeline.csv"]
```

```bash
# macOS (convert to UTC with --timezone, or note the offset)
log show --style syslog --timezone UTC --start "2026-12-03 14:00:00" --end "2026-12-03 15:00:00" \
  --predicate 'process == "sshd" OR process == "sudo" OR process == "loginwindow"' > mac_events.log

# Kali / Ubuntu
TZ=UTC journalctl --since "2026-12-03 14:00:00" --until "2026-12-03 15:00:00" -o short-iso > kali_events.log

# Merge (simple): prefix each line with host, convert to "ISO-time,host,message", then sort
awk '{print $1" "$2",macbook,"$0}' mac_events.log > t1.csv
awk '{print $1",kali,"$0}' kali_events.log > t2.csv
cat t1.csv t2.csv | sort > timeline.csv
sha256sum mac_events.log kali_events.log timeline.csv

# Optional (heavier): plaso/log2timeline super-timeline from a disk image
# log2timeline.py --storage-file case.plaso INC_ubuntu.dd && psort.py -o l2tcsv -w supertimeline.csv case.plaso
```

The dates in the commands are placeholders; use the incident window. Note that the macOS `log show` timestamp format differs from journald's ISO format, so check and fix the column alignment by hand before sorting.

**Timeline template:**

| # | Time (UTC) | Host | Source | Event | Evidence item # |
|---|---|---|---|---|---|
| 1 | | macbook | unified log | | E-0x |
| 2 | | kali-admin | journald | | |
| 3 | | ubuntu-srv | auth.log | | |
| 4 | | OPNsense | filterlog | | |

## To complete in the lab

| Step | Action | Result (fill in) | Screenshot |
|---|---|---|---|
| 1 | Run `ir_live_collect.sh` on Ubuntu; record the manifest hash | | `[ ] R4_live_collect_run.png` |
| 2 | Show `11_ss_listening.txt` and `20_ps_tree.txt` excerpts | | `[ ] R4_live_ss_ps.png` |
| 3 | Acquire memory (LiME or `dumpvmcore`) + hash | | `[ ] R4_memory_acquired.png` |
| 4 | `vol ... linux.pslist`, `linux.bash`, `linux.sockstat` | | `[ ] R4_vol_pslist.png`, `[ ] R4_vol_bash.png`, `[ ] R4_vol_sockstat.png` |
| 5 | Disk image (dc3dd or clonemedium) + hash verification | | `[ ] R4_disk_image_hash.png` |
| 6 | Fill in the chain-of-custody form for E-01…E-05 | | – |
| 7 | Build `timeline.csv` from macOS + Kali for the R2 SSH test | | `[ ] R4_timeline.png` |

## Sources

- [Week 4 Day 2](../Network_Lab/documents/home%20lab%203-month%20project%20week%204/Home%20Lab%20Project%20Week%204%20Day%202.pdf), [Week 5 Day 1](../Network_Lab/documents/home%20lab%203-month%20project%20week%205/Home%20lab%20Week%205%20day1.pdf)
- [Digital Forensics 1 Rubric 1](../digital_forensics_1/Digital%20Forensics%201%20Rubric%201.pdf)
- Volatility 3 documentation (Linux plugins, symbol tables); LiME README; dc3dd man page; RFC 3227; NIST SP 800-86.
