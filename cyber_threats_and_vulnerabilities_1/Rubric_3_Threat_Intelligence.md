# Rubric 3: Implement Threat Intelligence Principles

## Rubric requirement (verbatim)

> Implement Threat Intelligence Principles: analysis of 2 IoCs with detection methods and how they indicate threats; OpenCTI via Docker or system install, configuration of at least 2 connectors, setup + connector docs, basic usage demo.

## Status summary

| Sub-requirement | Status | Notes |
|-----------------|--------|-------|
| Analysis of 2 IoCs with detection methods | ✅ | 2 real IoCs from the QuasarRAT sample I analysed in R1 (C2 domain/IP, file hash + mutex); 2 additional indicators from my own lab data |
| OpenCTI installed (Docker) | ⬜ | Deployment steps ready; RAM is the blocker |
| At least 2 connectors configured | ⬜ | Plan: MITRE ATT&CK + CISA KEV (or AlienVault OTX) |
| Setup and connector documentation | 🟡 | Written below; needs real screenshots |
| Basic usage demo | ⬜ | Demo script below |

## Evidence from my lab (real, linked)

- IoC 1 and IoC 2 source: VMRay dynamic analysis report #32554818 of a QuasarRAT sample (VMRay is one of the sandboxes shown in VirusTotal's Behavior tab): [evidence/VMRay_QuasarRAT_Dynamic_Analysis_Report_32554818.pdf](evidence/VMRay_QuasarRAT_Dynamic_Analysis_Report_32554818.pdf). Full analysis in [Rubric 1](Rubric_1_Threat_Analysis.md).
- Additional indicator A source: Wk6 SYN scan and its Wireshark analysis (filter `tcp.flags.syn == 1 && tcp.flags.ack == 0 && ip.src == 192.168.78.3`, Statistics > Conversations showed one source touching about 1,000 ports): [Week 6 Day 1](../Network_Lab/documents/home%20lab%203-month%20project%20week%206/Home%20Lab%20Project%20Week%206,%20Day%201.pdf), [Week 6 Day 2](../Network_Lab/documents/home%20lab%203-month%20project%20week%206/Home%20Lab%20Project%20Week%206,%20Day%202.pdf)
- Additional indicator B source: LogSentinel rule `psbad` (EventID 4104 with encoded / download / IEX content, severity high) in [logsentinel.py](../tools/logsentinel/logsentinel.py), and the real LogSentinel run on my Windows 11 host on 2026-11-09 (239 events, 1 HIGH "Suspicious PowerShell script block"), summarised in my [AI integration document](../learning/_Documentation%20of%20AI%20Integration%20in%20the%20Home%20Lab.pdf). The HTML report with real host logs is intentionally not in the repo.
- RAM limitation: [Week 12 Day 3](../Network_Lab/documents/home%20lab%203-month%20project%20week%2012/Home%20Lab%20Project%20Week%2012,%20Day%203.pdf) notes that hardware RAM caps prevented a dedicated SIEM.

## Deliverable

### A. IoC analysis

IoCs are defanged (`[.]`). Both come from the VMRay report of the QuasarRAT sample (verdict MALICIOUS, Backdoor).

#### IoC 1: C2 domain and IP `c2[.]ethanremote[.]co[.]uk` -> 185.198.58[.]107 (network indicator)

| Field | Value |
|-------|-------|
| Type | Network IoC: domain name + IPv4 address (Pyramid of Pain: easy for the attacker to change, so short-lived) |
| Observable | DNS query for `c2[.]ethanremote[.]co[.]uk` resolving to 185.198.58[.]107, then outbound TCP 443 from `Client.exe`; also present in the extracted QuasarRAT 3.1.5 configuration |
| How it was detected | Sandbox DNS/network capture (client.exe resolves the host and opens TCP 443), reputation analysis (domain labelled Mal/HTMLGen-A, IP marked MALICIOUS), and configuration extraction from memory |
| What it indicates | An infected host is beaconing to the RAT operator's command-and-control server: remote control, keylogging output and data leave over this channel (ATT&CK T1071, T1573 encrypted channel on 443) |
| Related indicator | External IP check `hxxp://ip-api[.]com/json/` (208.95.112[.]1). Not malicious by itself, but a workstation calling it right after a new executable runs is suspicious |
| Detection in my lab | (1) OPNsense: alias `BLOCK_C2` with the IP and a logged block rule on LAN/DMZ outbound; Unbound DNS override/blocklist for the domain with query logging. (2) Suricata rule idea: `alert dns any any -> any any (msg:"QuasarRAT C2 domain"; dns.query; content:"ethanremote.co.uk"; nocase; sid:1000001; rev:1;)`. (3) Wazuh: CDB list of bad domains/IPs matched against DNS/firewall logs. (4) LogSentinel: the firewall block lines from OPNsense filterlog appear in its report and the IP is correlated across tools |
| False positives | Low for the domain; the IP may be shared hosting and could be reassigned later, so age out IP blocks |
| Response | Find the internal host that queried it, isolate it, hunt for IoC 2 on that host |

#### IoC 2: File hash SHA256 `a63cffc78eea1c004b2e56ef5ae6573662376b5c6ec8ebbaef27cac7344fc743` + mutex `$Sxr-qQ88NOzcxUD13luvXs` (host indicators)

| Field | Value |
|-------|-------|
| Type | Host IoC: file hash (MD5 b0aa5b2850e7ccb9d79fb2d3ec351a9f, SHA1 4e4a0dffc782a9fbece9de231413800495cca3ac, ImpHash f34d5f2d4577ed6d9ceec516c1f5a744) and a mutex name |
| Observable | 413 KB x86 executable `file.exe`, copied to `AppData\Roaming\SubDir\Client.exe`; both processes create the mutex `$Sxr-qQ88NOzcxUD13luvXs` |
| How it was detected | Hash lookup on VirusTotal leading to the VMRay report; YARA rules "QuasarRAT" and "xRAT_1" matched the file and memory; reputation Mal/Generic-S |
| What it indicates | The exact QuasarRAT build is present (hash) or running (mutex) on a host. The hash is brittle (one byte change defeats it); the mutex and ImpHash survive small rebuilds better |
| Detection in my lab | (1) PowerShell hunt: `Get-ChildItem C:\Users\*\AppData\Roaming -Recurse -File -ErrorAction SilentlyContinue | Get-FileHash -Algorithm SHA256 | Where-Object Hash -eq '<SHA256>'`. (2) Sysmon EventID 1/11 hashes compared to the IoC list in Wazuh. (3) YARA scan with the public QuasarRAT rule. (4) Companion behaviours LogSentinel can see: Defender configuration change / exclusion (EventID 5007; `avoff` rule covers 5001/5010/5012) and hidden PowerShell (`psbad`, 4104) |
| False positives | Essentially none for an exact SHA256 match |
| Response | Isolate host, collect memory (mutex/injected iexplore.exe), remove Run key and logon scheduled task, restore hosts file and Defender settings, rebuild, reset credentials |

### A2. Additional indicators from my own lab data

#### Indicator A: Single-source TCP SYN sweep (network / behavioural indicator)

| Field | Value |
|-------|-------|
| Type | Network behaviour (Pyramid of Pain: tools/TTP level, harder to change than an IP) |
| Observable | One source IP (lab: 192.168.78.3) sending SYN packets to about 1,000 destination ports on one host (192.168.78.5) in seconds, with RST replies from closed ports and SYN-ACK then RST on open ports (half-open) |
| ATT&CK | T1046 Network Service Discovery; T1595.001 Active Scanning: Scanning IP Blocks (when external) |
| Why it indicates a threat | Reconnaissance normally precedes exploitation. The scan reveals which services exist (in Wk6: FTP 21, telnet 23) and therefore what to attack next |
| Detection methods | (1) Wireshark display filter `tcp.flags.syn == 1 && tcp.flags.ack == 0` plus Statistics > Conversations to count ports per source. (2) Firewall log threshold: LogSentinel flags a source with blocked packets to >= 15 ports or >= 10 destinations as "Port scan / sweep" (high). (3) IDS: Suricata/Snort scan signatures (e.g. ET SCAN rules) |
| False positives | Authorised vulnerability scanners, monitoring tools; whitelist known scanner IPs |
| Response | Confirm whether the source is authorised; if not, block at the firewall and watch for follow-up connections to the discovered open ports |

#### Indicator B: Encoded PowerShell in a script-block log (host indicator)

| Field | Value |
|-------|-------|
| Type | Host artefact: Windows PowerShell Operational log, EventID 4104 (script block logging) |
| Observable | Script block text containing `-enc` / `-EncodedCommand`, `FromBase64String`, `DownloadString`, `Net.WebClient`, `IEX` / `Invoke-Expression` |
| ATT&CK | T1059.001 PowerShell; T1027 Obfuscated Files or Information; T1105 Ingress Tool Transfer (when downloading) |
| Why it indicates a threat | Attackers encode PowerShell to hide intent from simple string matching and use download cradles to pull second-stage payloads |
| Detection methods | (1) LogSentinel regex rule `psbad` on EventID 4104 (severity high). (2) Event Viewer: Applications and Services Logs > Microsoft > Windows > PowerShell > Operational, filter ID 4104. (3) Decode the Base64 and review the plain text. (4) Correlate with parent process (Sysmon EventID 1) |
| False positives | Legitimate admin and vendor scripts also use Base64 (my 2026-11-09 alert was judged not a confirmed compromise by the AI review) |
| Response | Decode, identify user and parent process, compare with known software; escalate if it downloads from unknown hosts |

### B. OpenCTI deployment (Docker)

**RAM caveat.** OpenCTI with Elasticsearch, Redis, RabbitMQ, MinIO and workers needs roughly 16 GB RAM for a usable instance. My Wk12 review recorded that RAM caps prevented a SIEM in the lab, so I plan to run OpenCTI on the Windows host with Docker Desktop while the lab VMs are powered off, or on a cloud lab VM if the host cannot cope.

Setup steps (from the official OpenCTI Docker repository):

```bash
git clone https://github.com/OpenCTI-Platform/docker.git opencti-docker
cd opencti-docker
cp .env.sample .env
# Edit .env: set OPENCTI_ADMIN_EMAIL, OPENCTI_ADMIN_PASSWORD (strong, not reused),
# OPENCTI_ADMIN_TOKEN and every *_ID field to a fresh UUIDv4, e.g.:
python3 -c "import uuid; print(uuid.uuid4())"
# Elasticsearch on Linux needs:
sudo sysctl -w vm.max_map_count=1048575
docker compose up -d
docker compose ps        # all containers healthy
# UI: http://localhost:8080
```

The `.env` file holds secrets and must never be committed to this repo.

Connector plan (each is a service block in `docker-compose.yml` with its own `CONNECTOR_ID` UUID):

| Connector | Type | Why | Key settings |
|-----------|------|-----|--------------|
| MITRE ATT&CK (`opencti/connector-mitre`) | External import | Gives the ATT&CK matrix, groups (menuPass G0045), software (QuasarRAT S0262) and techniques used in R1 | `OPENCTI_TOKEN`, `CONNECTOR_ID`, interval |
| CISA KEV (`opencti/connector-cisa-known-exploited-vulnerabilities`) | External import | Flags which CVEs from my scan (R2) are known-exploited | `OPENCTI_TOKEN`, `CONNECTOR_ID` |
| Alternative: AlienVault OTX | External import | Pulses with IoCs | Needs a free OTX API key (kept in `.env`) |

Usage demo plan:

1. Search "menuPass" (APT10, G0045) and "QuasarRAT" and view their ATT&CK techniques.
2. Search CVE-2011-2523 and CVE-2010-2075; check whether KEV lists them.
3. Create Observables for IoC 1 (domain + IP) and IoC 2 (SHA256), link them to the Malware entity QuasarRAT (S0262), and check whether any connector already knows them.

## To complete in the lab

- [ ] Confirm free RAM on host "Haitham" (Task Manager) before starting
- [ ] `docker compose up -d` and all containers healthy. Screenshot: R3_opencti_containers.png
- [ ] Log in to the UI. Screenshot: R3_opencti_dashboard.png
- [ ] Data > Ingestion > Connectors shows 2 connectors running. Screenshot: R3_opencti_connectors.png
- [ ] Demo: menuPass intrusion set and QuasarRAT malware entity. Screenshot: R3_opencti_menupass.png
- [ ] Demo: CVE lookup. Screenshot: R3_opencti_cve.png

| Check | Result |
|-------|--------|
| Host RAM free before start | |
| Containers healthy (count) | |
| Connector 1 status / objects imported | |
| Connector 2 status / objects imported | |

## Sources

- OpenCTI documentation, https://docs.opencti.io/ ; Docker repo, https://github.com/OpenCTI-Platform/docker
- OpenCTI connectors, https://github.com/OpenCTI-Platform/connectors
- CISA Known Exploited Vulnerabilities catalog, https://www.cisa.gov/known-exploited-vulnerabilities-catalog
- MITRE ATT&CK T1046, T1059.001, T1027, T1105
- Microsoft: about logging Windows (PowerShell script block logging)
