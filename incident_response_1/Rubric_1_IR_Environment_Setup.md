# Rubric 1 – IR Environment Setup

[← Back to course README](README.md)

## Rubric requirement (verbatim)

> IR Environment Setup: installation and configuration of Wazuh SIEM on Parrot OS (VirtualBox) with evidence of basic agent deployment, log collection configuration from Parrot OS, and creation of 3 custom alert rules for security events. Configuration of Wireshark on Parrot OS with proper capture filters. Volatility framework in Parrot OS with proper memory analysis configuration. System logging configured to collect both Parrot OS and macOS logs with evidence of successful ingestion into Wazuh dashboard. Documentation and evidence of functionality.

**Platform note:** My lab uses **Kali Linux** instead of Parrot OS (approved by the instructor). Both are Debian-based, so every `apt` command below is the same on Parrot. Hypervisor: **VirtualBox on my Windows 11 host**. I started on UTM on my MacBook in Weeks 3–5, and the MacBook is the macOS log source for this course.

## Status summary

| Sub-requirement | Status | Notes |
|---|---|---|
| Wazuh SIEM installed (VirtualBox) | ⬜ To complete in lab | I never deployed it. My Week 12 Day 3 review records that RAM limits stopped me from running a SIEM. The install guide is below. |
| Agent deployment (Kali, Ubuntu, macOS) | ⬜ To complete in lab | Steps and config are below. |
| Log collection from Kali (auth.log / journald) | ⬜ To complete in lab | `ossec.conf` `<localfile>` blocks are written below. |
| 3 custom alert rules | 🟡 Written, not tested | [`wazuh/local_rules.xml`](wazuh/local_rules.xml) holds rules 100100/100101, 100110/100111 and 100120–100122. I still need to run the tests. |
| Wireshark with proper capture filters | ✅ Evidenced (Wk5–6) | I used `host 192.168.78.5`, `host 192.168.78.5 and port 21` and `tcpdump ... 'tcp port 23'`. |
| Volatility configured | ⬜ To complete in lab | I never ran Volatility. A LiME-style module build failed on Kali kernel 6.19.14 (DF1 R1), and the header fix is documented. |
| macOS + Kali logs ingested into Wazuh dashboard | ⬜ To complete in lab | LogSentinel can parse the macOS unified log, but I never ran it on macOS. |
| Lightweight SIEM-like tooling | 🟡 Related evidence | My own tool, LogSentinel, ran on the Windows host and produced real HIGH alerts (see R2/R5). It is not Wazuh. |

## Evidence from my lab (real, linked)

- **Wireshark / tcpdump capture filters (✅):**
  - Week 5 Day 4: `sudo tcpdump -i any -A 'tcp port 23' -w telnet-capture.pcap`, capture filter `host 192.168.78.5 and port 21`, and display filters `tcp.port==23`, `tcp.port==21` and `tcp.port==80`. I saved the evidence with *Export Specified Packets*. Source: [Week 5 Day 4](../Network_Lab/documents/home%20lab%203-month%20project%20week%205/Home%20Lab%20Project%20Week%205,%20Day%204.pdf)
  - Week 6 Day 2–4: capture filter `host 192.168.78.5` and display filter `tcp.flags.syn == 1 && tcp.flags.ack == 0 && ip.src == 192.168.78.3` on `week6-day2-nmap-scan.pcapng`. Source: [Week 6 Day 2](../Network_Lab/documents/home%20lab%203-month%20project%20week%206/Home%20Lab%20Project%20Week%206,%20Day%202.pdf)
- **Memory acquisition attempt (🟡, failed honestly):** building the RAM-acquisition kernel module on Kali failed with `/lib/modules/6.19.14+kali-amd64/build: No such file or directory`. The fix was `sudo apt install linux-headers-$(uname -r) -y`, then `make clean` and `make`. I have no evidence of a successful dump. Source: [Digital Forensics 1 Rubric 1](../digital_forensics_1/Digital%20Forensics%201%20Rubric%201.pdf)
- **Why there is no SIEM yet:** my Week 12 Day 3 review records the limitation that consumer hardware capped RAM and prevented a dedicated SIEM. It lists "Deploy an open-source SIEM layer (e.g., Wazuh…)" as Phase 1 of the roadmap. Source: [Week 12 Day 3](../Network_Lab/documents/home%20lab%203-month%20project%20week%2012/Home%20Lab%20Project%20Week%2012,%20Day%203.pdf)
- **LogSentinel (my log-triage tool):** it collects macOS unified logs (`log show --style syslog --last Nh --predicate ...` for sshd, sudo, su, authd, loginwindow, socketfilterfw and XProtect). It also reads journald, auth.log and Wazuh `alerts.json`. The README says it has not yet been tested on macOS or inside the VMs. Source: [tools/logsentinel/README.md](../tools/logsentinel/README.md), [TEST-RESULTS.md](../tools/logsentinel/TEST-RESULTS.md)

## Deliverable

### 1. Target architecture

```mermaid
flowchart LR
  subgraph HOST["Windows 11 host (VirtualBox)"]
    subgraph LAN["intnet LAN 192.168.10.0/24"]
      KALI["Kali 192.168.10.10<br/>wazuh-agent, Wireshark,<br/>Volatility 3, LiME"]
      WZ["Wazuh all-in-one (OVA)<br/>192.168.10.20 (adapter 1)<br/>+ bridged adapter 2"]
    end
    subgraph DMZ["dmz 192.168.20.0/24"]
      UBU["Ubuntu 192.168.20.10<br/>wazuh-agent (sshd target)"]
    end
    OPN["OPNsense<br/>em1 192.168.10.1 / em2 192.168.20.1<br/>filterlog -> syslog UDP 514"]
  end
  MAC["MacBook (macOS)<br/>wazuh-agent pkg<br/>/Library/Ossec"]
  KALI -- "1514/1515 TCP" --> WZ
  UBU -- "1514/1515 TCP via OPNsense rule" --> OPN --> WZ
  OPN -- "syslog 514/udp" --> WZ
  MAC -- "1514/1515 TCP over home Wi-Fi (bridged)" --> WZ
```

**RAM plan.** Wazuh all-in-one (indexer, manager and dashboard) needs about **4 GB minimum and 8 GB recommended**. To make room, run only Wazuh, OPNsense (1 GB), Ubuntu (1–2 GB) and Kali (2 GB) at the same time, and shut down Metasploitable and any other VMs. Check free memory in Task Manager first.

| Option | When to use | Notes |
|---|---|---|
| **A. Wazuh OVA** (recommended) | Easiest path | Import the official `wazuh-4.x.x.ova` in VirtualBox (File → Import Appliance). Set RAM to 4096–6144 MB. Adapter 1 = Internal Network `intnet` (static 192.168.10.20). Adapter 2 = Bridged to the Wi-Fi NIC so the MacBook agent and my host browser can reach it. |
| B. Docker single-node on the Windows host | If VM RAM is too tight | `git clone https://github.com/wazuh/wazuh-docker -b v4.x.x`, `cd wazuh-docker/single-node`, `docker compose -f generate-indexer-certs.yml run --rm generator`, then `docker compose up -d`. Agents point at the host's LAN IP. OPNsense needs a pass rule because `Private_Nets` egress is denied for the DMZ. |
| C. All-in-one script on a fresh Ubuntu 22.04/24.04 VM | If an OVA is not wanted | `curl -sO https://packages.wazuh.com/4.x/wazuh-install.sh && sudo bash ./wazuh-install.sh -a`. The script prints the `admin` password at the end; store it in a password manager, never in the repo. |

**Firewall change this requires (OPNsense).** On the DMZ interface, add a rule **above** "block DMZ → LAN": pass TCP from `UBUNTU_SRV` to the Wazuh host (new alias `WAZUH_MGR` = 192.168.10.20) on ports 1514 and 1515, logged. Everything else from the DMZ to the LAN stays blocked.

### 2. Wazuh manager configuration

After install, open the dashboard at `https://<wazuh-ip>` and log in as `admin`. Then edit `/var/ossec/etc/ossec.conf` on the manager:

```xml
<!-- receive OPNsense filterlog over syslog -->
<remote>
  <connection>syslog</connection>
  <port>514</port>
  <protocol>udp</protocol>
  <allowed-ips>192.168.10.1</allowed-ips>
  <local_ip>192.168.10.20</local_ip>
</remote>
```

In OPNsense, go to **System → Settings → Logging → Remote**, add a destination: UDP, 192.168.10.20:514, applications *filter (filterlog)*, level *informational*. Copy [`wazuh/local_rules.xml`](wazuh/local_rules.xml) to `/var/ossec/etc/rules/local_rules.xml`, then:

```bash
sudo /var/ossec/bin/wazuh-logtest          # paste test lines (see section 4)
sudo systemctl restart wazuh-manager
sudo /var/ossec/bin/agent_control -l       # list connected agents
```

### 3. Agent deployment

**Kali 192.168.10.10 and Ubuntu 192.168.20.10 (deb):**

```bash
curl -s https://packages.wazuh.com/key/GPG-KEY-WAZUH | sudo gpg --no-default-keyring \
  --keyring gnupg-ring:/usr/share/keyrings/wazuh.gpg --import && sudo chmod 644 /usr/share/keyrings/wazuh.gpg
echo "deb [signed-by=/usr/share/keyrings/wazuh.gpg] https://packages.wazuh.com/4.x/apt/ stable main" \
  | sudo tee /etc/apt/sources.list.d/wazuh.list
sudo apt update
sudo WAZUH_MANAGER="192.168.10.20" WAZUH_AGENT_NAME="kali-admin" apt install -y wazuh-agent   # Ubuntu: ubuntu-srv
sudo systemctl daemon-reload && sudo systemctl enable --now wazuh-agent
sudo systemctl status wazuh-agent
```

Kali log collection (`/var/ossec/etc/ossec.conf` on the agent). Recent Kali releases log to journald only, so either install rsyslog to get `/var/log/auth.log` or use the journald reader. The journald reader is supported in recent Wazuh 4.x; check the docs for my installed version.

```bash
sudo apt install -y rsyslog && sudo systemctl enable --now rsyslog   # creates /var/log/auth.log
```

```xml
<localfile>
  <log_format>syslog</log_format>
  <location>/var/log/auth.log</location>
</localfile>
<localfile>
  <log_format>syslog</log_format>
  <location>/var/log/syslog</location>
</localfile>
<!-- alternative / additional, if supported by the installed version -->
<localfile>
  <log_format>journald</log_format>
  <location>journald</location>
</localfile>
```

On Ubuntu, also run `sudo ufw logging on` so that `[UFW BLOCK]` lines reach the kernel log for rule 100121.

**macOS (MacBook) agent:**

```bash
# download the pkg for my architecture (arm64 or intel64) from the Wazuh 4.x packages list, then:
echo "WAZUH_MANAGER='<wazuh bridged IP>'" > /tmp/wazuh_envs
sudo installer -pkg ./wazuh-agent-4.x.x-1.arm64.pkg -target /
sudo /Library/Ossec/bin/wazuh-control start
sudo /Library/Ossec/bin/wazuh-control status
```

macOS unified-log collection (`/Library/Ossec/etc/ossec.conf`). These are the same processes LogSentinel already filters on:

```xml
<localfile>
  <location>macos</location>
  <log_format>macos</log_format>
  <query type="log,activity" level="info">process == "sshd" OR process == "sudo" OR process == "su" OR process == "authd" OR process == "loginwindow" OR process == "socketfilterfw" OR process == "XProtect"</query>
</localfile>
```

Generate an event by running `ssh nosuchuser@localhost` on the Mac with Remote Login enabled. Then look for it in **Threat Hunting**, filtered on `agent.name: macbook`.

### 4. The three custom rules ([`wazuh/local_rules.xml`](wazuh/local_rules.xml))

| # | Rule ID(s) | Security event | Logic | Level | MITRE |
|---|---|---|---|---|---|
| 1 | **100100** (+100101 escalation) | SSH brute force against the lab | 5 × rule 5760 (failed password) from the same `srcip` within 120 s. 100101 fires if an `authentication_success` follows from that IP within 10 min. | 10 / 13 | T1110.001, T1078 |
| 2 | **100110** (+100111 companion) | New local user created / root shell via sudo | Child of 5902 (useradd). 100111 is a child of 5402 whose `COMMAND=` is bash/sh/su/`sudo -i`. | 12 / 10 | T1136.001, T1548.003 |
| 3 | **100120** (+100121/100122 host variant) | Port scan | 15 OPNsense filterlog drops (87701) from one source to different destination ports within 60 s. The variant does the same with ufw `[UFW BLOCK]` lines. | 10 | T1046 |

**How to test each one. Only run these against my own lab VMs.**

| Rule | Test command (from Kali 192.168.10.10 → Ubuntu 192.168.20.10) | Expected |
|---|---|---|
| 100100 | `for i in $(seq 1 6); do sshpass -p 'wrongpass' ssh -o StrictHostKeyChecking=no labtest@192.168.20.10 exit; done` (or `hydra -l labtest -P /usr/share/wordlists/fasttrack.txt -t 4 ssh://192.168.20.10` with a short list) | 5760 ×6, then **100100** with `srcip 192.168.10.10` |
| 100101 | Right after 100100, log in successfully: `ssh <real lab user>@192.168.20.10` | **100101** level 13 |
| 100110 | On Ubuntu: `sudo useradd -m irtest` (remove afterwards with `sudo userdel -r irtest`) | 5902 → **100110** |
| 100111 | On Ubuntu: `sudo -i` then `exit` | 5402 → **100111** |
| 100120 | `sudo nmap -sS -p 1-200 192.168.20.10` (OPNsense blocks LAN→DMZ except 22/80) | 87701 burst → **100120** |
| 100122 | On Ubuntu with `ufw default deny incoming`: the same nmap scan | **100121** ×15 → **100122** |

### 5. Wireshark on Kali – capture-filter configuration

Setup: `sudo apt install -y wireshark`. Answer "Yes" to the non-root capture prompt, then run `sudo usermod -aG wireshark $USER` and log out and back in.

| Purpose | Capture filter (BPF) | Status |
|---|---|---|
| Everything to/from the target | `host 192.168.78.5` | ✅ used Wk6 |
| FTP to the target | `host 192.168.78.5 and port 21` | ✅ used Wk5 |
| Telnet credential capture (tcpdump) | `tcp port 23` | ✅ used Wk5 |
| SSH brute-force evidence (current lab) | `host 192.168.20.10 and tcp port 22` | recommended |
| SYN-only scan detection | `tcp[tcpflags] & (tcp-syn) != 0 and tcp[tcpflags] & (tcp-ack) == 0` | recommended |
| Exclude SIEM agent noise | `not (port 1514 or port 1515)` | recommended |
| DNS from DMZ | `src net 192.168.20.0/24 and udp port 53` | recommended |

Save a reusable capture profile under *Capture → Capture Filters → +*, named `LAB-SSH`, `LAB-SYN` and so on.

### 6. Volatility 3 + LiME on Kali

```bash
# Volatility 3
sudo apt install -y pipx python3-dev && pipx ensurepath
pipx install volatility3            # provides `vol`
vol -h | head                       # verify
# (alternative) git clone https://github.com/volatilityfoundation/volatility3 && cd volatility3 && pip install -r requirements.txt

# LiME acquisition module (the real failure I hit in DF1 R1 was the missing kernel headers)
sudo apt install -y linux-headers-$(uname -r) build-essential git
git clone https://github.com/504ensicsLabs/LiME && cd LiME/src
make clean && make && ls -l lime-*.ko

# Linux symbol table (ISF) for THIS kernel - required for every linux.* plugin
sudo apt install -y golang linux-image-$(uname -r)-dbg     # debug vmlinux (large download)
git clone https://github.com/volatilityfoundation/dwarf2json && cd dwarf2json && go build
./dwarf2json linux --elf /usr/lib/debug/boot/vmlinux-$(uname -r) \
  --system-map /boot/System.map-$(uname -r) > kali-$(uname -r).json
xz kali-$(uname -r).json
mkdir -p ~/vol-symbols/linux && mv kali-$(uname -r).json.xz ~/vol-symbols/linux/
# use: vol -s ~/vol-symbols -f <dump>.lime linux.pslist
```

Acquisition and analysis steps are in [Rubric 4](Rubric_4_Digital_Evidence_Management.md).

## To complete in the lab

| Step | Command / action | Result (fill in) | Screenshot |
|---|---|---|---|
| 1 | Import Wazuh OVA, start it, log into the dashboard | | `[ ] R1_wazuh_dashboard_login.png` |
| 2 | Install agent on Kali | | `[ ] R1_agent_kali_active.png` |
| 3 | Install agent on Ubuntu + OPNsense 1514/1515 rule | | `[ ] R1_opnsense_wazuh_rule.png` |
| 4 | Install agent on macOS + `macos` localfile | | `[ ] R1_agent_macos_active.png` |
| 5 | *Agents* page shows 3 agents **Active** | | `[ ] R1_wazuh_agents_active.png` |
| 6 | Kali auth.log/journald event visible in Threat Hunting | | `[ ] R1_ingest_kali.png` |
| 7 | macOS sshd/sudo event visible in Threat Hunting | | `[ ] R1_ingest_macos.png` |
| 8 | `local_rules.xml` loaded; `wazuh-logtest` matches 100100 | | `[ ] R1_logtest_100100.png` |
| 9 | Rule tests 100100 / 100110 / 100120 fire on the dashboard | | `[ ] R1_custom_rules_fired.png` |
| 10 | Wireshark saved capture filters | | `[ ] R1_wireshark_capture_filters.png` |
| 11 | `vol -h` works; LiME `.ko` built; ISF json in place | | `[ ] R1_volatility_ready.png` |

## Sources

- [Week 5 Day 4 – cleartext captures](../Network_Lab/documents/home%20lab%203-month%20project%20week%205/Home%20Lab%20Project%20Week%205,%20Day%204.pdf)
- [Week 6 Day 2 – Wireshark Nmap analysis](../Network_Lab/documents/home%20lab%203-month%20project%20week%206/Home%20Lab%20Project%20Week%206,%20Day%202.pdf)
- [Week 9 Day 4 – OPNsense rules/aliases](../Network_Lab/documents/home%20lab%203-month%20project%20week%209/Home%20Lab%20Project%20Week%209,%20Day%204.pdf)
- [Week 12 Day 3 – limitations & roadmap](../Network_Lab/documents/home%20lab%203-month%20project%20week%2012/Home%20Lab%20Project%20Week%2012,%20Day%203.pdf)
- [Digital Forensics 1 Rubric 1 – kernel-header failure](../digital_forensics_1/Digital%20Forensics%201%20Rubric%201.pdf)
- [LogSentinel README](../tools/logsentinel/README.md)
- Wazuh documentation (installation guide, agent enrollment, ruleset XML syntax); Volatility 3 and LiME project READMEs.
