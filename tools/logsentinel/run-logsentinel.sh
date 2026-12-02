#!/bin/sh
# ---- LogSentinel launcher for Linux / macOS / BSD (OPNsense, pfSense). ----
# Run:  sh run-logsentinel.sh        (extra options are passed through, e.g. --hours 72 --offline)
cd "$(dirname "$0")" || exit 1

# 1) find a working Python 3.8+
PY=""
for c in python3 python /usr/local/bin/python3 /usr/local/bin/python3.* /opt/homebrew/bin/python3; do
  if command -v "$c" >/dev/null 2>&1 && "$c" -c 'import sys; sys.exit(0 if sys.version_info >= (3, 8) else 1)' >/dev/null 2>&1; then
    PY="$c"; break
  fi
done
if [ -z "$PY" ]; then
  echo "Python 3.8+ not found."
  case "$(uname -s)" in
    Darwin)  echo "Install it with:  xcode-select --install   (or from https://www.python.org)";;
    FreeBSD) echo "Install it with:  pkg install -y python3";;
    *)       echo "Install it with:  sudo apt install python3   (or dnf/yum/pacman equivalent)";;
  esac
  printf "Press Enter to close... "; read _ 2>/dev/null; exit 1
fi

# 2) run as root so every log is readable (asks for your password once)
if [ "$(id -u)" -ne 0 ]; then
  echo "Administrator rights are needed to read all logs - enter your password if asked."
  if command -v sudo >/dev/null 2>&1 && sudo -v 2>/dev/null; then
    sudo "$PY" logsentinel.py "$@"
  else
    echo "WARNING: sudo is not available, running without root - some logs will be unreadable."
    "$PY" logsentinel.py "$@"
  fi
else
  "$PY" logsentinel.py "$@"
fi

# 3) open the newest report as the normal user (never as root)
LATEST="$(ls -t reports/*.html 2>/dev/null | head -1)"
if [ -n "$LATEST" ]; then
  echo "Newest report: $PWD/$LATEST"
  case "$(uname -s)" in
    Darwin) open "$LATEST" >/dev/null 2>&1 ;;
    *) if [ -n "$DISPLAY$WAYLAND_DISPLAY" ] && command -v xdg-open >/dev/null 2>&1; then
         ( [ "$(id -u)" -eq 0 ] && [ -n "$SUDO_USER" ] && su "$SUDO_USER" -c "xdg-open '$LATEST'" || xdg-open "$LATEST" ) >/dev/null 2>&1 &
       fi ;;
  esac
fi
if [ -t 0 ]; then printf "\nDone. Press Enter to close... "; read _; fi
