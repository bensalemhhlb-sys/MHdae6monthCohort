"""Generates fake lab logs (auth.log, Suricata eve.json, Wazuh alerts, OPNsense filterlog, nginx) for testing."""
import json, datetime as dt, os, random
random.seed(1)
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples"); os.makedirs(out, exist_ok=True)
now = dt.datetime.now(dt.timezone.utc).replace(microsecond=0)
def t(mins): return now - dt.timedelta(minutes=mins)
ATT = "203.0.113.50"
# auth.log (syslog format, local time)
with open(os.path.join(out, "auth.log"), "w") as f:
    for i in range(30):
        ts = t(120 - i).astimezone().strftime("%b %e %H:%M:%S")
        u = random.choice(["root", "admin", "test", "ubuntu", "oracle", "pi"])
        f.write("%s web01 sshd[%d]: Failed password for %sinvalid user %s from %s port %d ssh2\n" % (ts, 2000 + i, "" if u == "root" else "", u, ATT, 40000 + i))
    ts = t(88).astimezone().strftime("%b %e %H:%M:%S")
    f.write("%s web01 sshd[2100]: Accepted password for ubuntu from %s port 41000 ssh2\n" % (ts, ATT))
    f.write("%s web01 useradd[2110]: new user: name=backdoor, UID=1002, GID=1002\n" % t(85).astimezone().strftime("%b %e %H:%M:%S"))
    f.write("%s web01 sudo:   ubuntu : TTY=pts/0 ; PWD=/tmp ; USER=root ; COMMAND=/tmp/x.sh\n" % t(84).astimezone().strftime("%b %e %H:%M:%S"))
    f.write("%s web01 kernel: Out of memory: Killed process 991 (mysqld)\n" % t(60).astimezone().strftime("%b %e %H:%M:%S"))
# suricata eve.json
with open(os.path.join(out, "eve.json"), "w") as f:
    for i in range(12):
        f.write(json.dumps({"timestamp": t(130 - i).strftime("%Y-%m-%dT%H:%M:%S.000000+0000"), "event_type": "alert", "src_ip": ATT, "src_port": 50000 + i, "dest_ip": "192.168.1.10", "dest_port": 80 + i, "proto": "TCP", "alert": {"signature": "ET SCAN Nmap Scripting Engine User-Agent Detected", "signature_id": 2009358, "severity": 2, "category": "Web Application Attack", "action": "allowed"}}) + "\n")
    f.write(json.dumps({"timestamp": t(70).strftime("%Y-%m-%dT%H:%M:%S.000000+0000"), "event_type": "alert", "src_ip": "192.168.1.10", "dest_ip": "198.51.100.7", "dest_port": 4444, "proto": "TCP", "alert": {"signature": "ET MALWARE Possible Reverse Shell Beacon", "signature_id": 2025000, "severity": 1, "category": "A Network Trojan was detected"}}) + "\n")
    for i in range(50):
        f.write(json.dumps({"timestamp": t(100).strftime("%Y-%m-%dT%H:%M:%S.000000+0000"), "event_type": "flow", "src_ip": "10.0.0.1"}) + "\n")
# wazuh alerts.json
with open(os.path.join(out, "alerts.json"), "w") as f:
    f.write(json.dumps({"timestamp": t(86).strftime("%Y-%m-%dT%H:%M:%S.000+0000"), "rule": {"level": 12, "description": "Multiple authentication failures followed by success", "id": "40112", "groups": ["authentication_success"]}, "agent": {"name": "web01"}, "data": {"srcip": ATT}}) + "\n")
    f.write(json.dumps({"timestamp": t(80).strftime("%Y-%m-%dT%H:%M:%S.000+0000"), "rule": {"level": 7, "description": "Integrity checksum changed: /etc/passwd", "id": "550", "groups": ["syscheck"]}, "agent": {"name": "web01"}, "data": {}}) + "\n")
# OPNsense filterlog
with open(os.path.join(out, "filter.log"), "w") as f:
    for p in range(1, 40):
        ts = t(140).strftime("%Y-%m-%dT%H:%M:%S+00:00")
        f.write("%s fw filterlog[123]: 5,,,02f4bab031b57d1e30553ce08e0ec131,igb0,match,block,in,4,0x0,,64,1234,0,none,6,tcp,60,%s,192.168.1.10,50000,%d,0,S,1,,,\n" % (ts, ATT, 1000 + p))
# nginx access
with open(os.path.join(out, "access.log"), "w") as f:
    for i in range(6):
        ts = t(110).strftime("%d/%b/%Y:%H:%M:%S +0000")
        f.write('%s - - [%s] "GET /index.php?id=1%%27%%20OR%%201=1--%%20 HTTP/1.1" 200 512 "-" "sqlmap/1.7"\n' % (ATT, ts))
    for i in range(60):
        f.write('%s - - [%s] "GET /admin%d HTTP/1.1" 404 150 "-" "Mozilla/5.0"\n' % (ATT, t(105).strftime("%d/%b/%Y:%H:%M:%S +0000"), i))
print("samples written to", out)
