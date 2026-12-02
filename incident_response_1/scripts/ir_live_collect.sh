#!/usr/bin/env bash
# =============================================================================
# ir_live_collect.sh - Live (volatile) data collection for the home-lab VMs
# Incident Response 1 - Rubric 4 deliverable (Mostafa Hirch, DAE cohort)
#
# Targets : Kali 192.168.10.10, Ubuntu 192.168.20.10 (any systemd Linux)
# Usage   : sudo ./ir_live_collect.sh <CASE-ID> [destination-dir]
# Example : sudo ./ir_live_collect.sh INC-2026-004 /media/kali/EVIDENCE
#
# Principles:
#  - Order of volatility: network + processes first, then logs/config.
#  - Write to EXTERNAL media / shared folder where possible, not the suspect disk.
#  - Every output file is SHA-256 hashed (SHA256SUMS.txt); the hash of that
#    manifest is printed at the end -> copy it onto the chain-of-custody form.
#  - Read-only commands only. Nothing on the system is changed or killed.
# =============================================================================
set -u

CASE="${1:-CASE-UNSET}"
DEST_ROOT="${2:-$PWD}"
HOST="$(hostname 2>/dev/null || echo unknown-host)"
TS="$(date -u +%Y%m%dT%H%M%SZ)"
OUT="${DEST_ROOT%/}/${CASE}_${HOST}_${TS}"

mkdir -p "$OUT" || { echo "[!] Cannot create $OUT"; exit 1; }
LOG="$OUT/collection.log"

echo "[*] Case: $CASE  Host: $HOST  Output: $OUT" | tee "$LOG"
echo "[*] Collector: $(id -un) uid=$(id -u)  Start (UTC): $(date -u +%FT%TZ)" | tee -a "$LOG"
if [ "$(id -u)" -ne 0 ]; then
  echo "[!] Not root: process owners / socket PIDs will be incomplete. Re-run with sudo." | tee -a "$LOG"
fi

# run <output-name> <command...> : captures stdout+stderr, header and exit code
run() {
  local name="$1"; shift
  local f="$OUT/${name}.txt"
  {
    echo "### collected_utc=$(date -u +%FT%TZ) host=$HOST cmd: $*"
    "$@" 2>&1
    echo "### exit_code=$?"
  } > "$f"
  echo "$(date -u +%FT%TZ) ok  $name" >> "$LOG"
}

# run only if the tool exists (keeps the script portable across Kali/Ubuntu)
run_if() {
  local name="$1"; local bin="$2"; shift 2
  if command -v "$bin" >/dev/null 2>&1; then
    run "$name" "$bin" "$@"
  else
    echo "$(date -u +%FT%TZ) skip $name ($bin not installed)" >> "$LOG"
  fi
}

# ---- 1. Time reference (record clock + skew before anything else) ----------
run 00_date             bash -c 'echo "local: $(date)"; echo "utc:   $(date -u)"; timedatectl 2>/dev/null'

# ---- 2. Network state (most volatile) --------------------------------------
run 10_ss_established   ss -antp
run 11_ss_listening     ss -tulpn
run_if 12_lsof_inet     lsof -i -n -P
run 13_ip_addr          ip a
run 14_ip_route         ip route
run 15_ip_neigh         ip neigh
run 16_resolv           cat /etc/resolv.conf

# ---- 3. Processes ----------------------------------------------------------
run 20_ps_tree          ps auxf
run 21_ps_detail        ps -eo pid,ppid,user,lstart,etime,stat,cmd --sort=pid
run 22_proc_exe_links   bash -c 'for p in /proc/[0-9]*; do printf "%s %s\n" "${p#/proc/}" "$(readlink "$p/exe" 2>/dev/null)"; done'
run 23_deleted_exe      bash -c 'ls -l /proc/[0-9]*/exe 2>/dev/null | grep -i deleted || echo "none found"'

# ---- 4. Users / sessions ---------------------------------------------------
run 30_who              who -a
run 31_w                w
run 32_last             last -F -n 50
run_if 33_lastb         lastb -F -n 50

# ---- 5. System identity & services -----------------------------------------
run 40_uname            uname -a
run 41_os_release       cat /etc/os-release
run 42_uptime           uptime
run 43_services_running systemctl list-units --type=service --state=running --no-pager
run 44_lsmod            lsmod
run 45_mounts           bash -c 'mount; echo; df -h'

# ---- 6. Firewall state ------------------------------------------------------
run_if 50_ufw           ufw status verbose
run_if 51_nft           nft list ruleset
run_if 52_iptables      iptables -S

# ---- 7. Persistence quick-look ---------------------------------------------
run 60_cron             bash -c 'ls -la /etc/cron* 2>/dev/null; for u in $(cut -d: -f1 /etc/passwd); do c=$(crontab -l -u "$u" 2>/dev/null) && echo "== $u" && echo "$c"; done'
run 61_systemd_timers   systemctl list-timers --all --no-pager
run 62_passwd_shells    bash -c 'grep -vE "(nologin|false)$" /etc/passwd'
run 63_tmp_listing      bash -c 'ls -la /tmp /var/tmp /dev/shm'

# ---- 8. Logs (recent) -------------------------------------------------------
run 70_journal_tail     journalctl -n 500 --no-pager -o short-iso
run 71_journal_ssh      bash -c 'journalctl -u ssh -u sshd --since "-24h" --no-pager -o short-iso'
run 72_journal_sudo     bash -c 'journalctl _COMM=sudo --since "-24h" --no-pager -o short-iso'
[ -f /var/log/auth.log ] && run 73_auth_log_tail tail -n 1000 /var/log/auth.log

# ---- 9. Integrity manifest --------------------------------------------------
echo "[*] End (UTC): $(date -u +%FT%TZ)" | tee -a "$LOG"
cd "$OUT" || exit 1
sha256sum ./*.txt > SHA256SUMS.txt
MANIFEST_HASH="$(sha256sum SHA256SUMS.txt | awk '{print $1}')"
echo
echo "[+] Collection complete: $OUT"
echo "[+] Files: $(ls -1 ./*.txt | wc -l)"
echo "[+] SHA-256 of SHA256SUMS.txt (write this on the chain-of-custody form):"
echo "    $MANIFEST_HASH"
echo
echo "[i] Optional archive:  tar -czf ${OUT}.tar.gz -C \"$(dirname "$OUT")\" \"$(basename "$OUT")\" && sha256sum ${OUT}.tar.gz"
