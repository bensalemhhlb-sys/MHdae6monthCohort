#!/usr/bin/env bash
# unix2_demo.sh - Unix 2 rubric demo for my Kali VM
# Author: Mostafa Hirch (DAE cohort, Semester 6)
#
# SAFETY: everything happens inside the sandbox directory $HOME/unix2_demo.
# The script never deletes, moves or edits anything outside that directory and
# never changes my login shell or dotfiles. Steps that change my environment
# permanently (chsh, editing ~/.zshrc) are PRINTED as instructions only.
#
# Usage on Kali:
#   chmod +x unix2_demo.sh
#   ./unix2_demo.sh            # runs with bash (shebang)
#   ./unix2_demo.sh | tee ~/unix2_demo_output.txt   # optional: keep a log
#
# Interactive parts (less, switching shells, prompt) must be typed by hand
# for the screenshots - see the README / Rubric docs.

set -euo pipefail

SANDBOX="$HOME/unix2_demo"

step() {
  printf '\n==================== %s ====================\n' "$1"
}

run() {
  # print the command, then run it
  printf '$ %s\n' "$*"
  "$@"
}

# Refuse to run if HOME is empty or "/" (paranoia guard)
if [ -z "${HOME:-}" ] || [ "$HOME" = "/" ]; then
  echo "HOME is not set safely; aborting." >&2
  exit 1
fi

# ---------------------------------------------------------------------------
step "R1/R2: mkdir with multiple arguments and an option"
# -p = option (create parents, no error if exists); 3 directory arguments
run mkdir -p "$SANDBOX"
cd "$SANDBOX"
run mkdir -p captures notes reports/archive
run ls -l

# ---------------------------------------------------------------------------
step "Create sample files to work with"
printf 'Kali Linux cybersecurity lab\nKali LAN 192.168.10.10\nUbuntu DMZ 192.168.20.10\n' > notes/lab-hosts.txt
printf 'OPNsense: block LAN net -> DMZ net (logged)\n' > notes/fw-rules.txt
for i in $(seq 1 60); do echo "line $i of a long log file"; done > reports/long.log
run ls -l notes reports

# ---------------------------------------------------------------------------
step "R1/R2: cp - multiple source arguments into one directory"
# two source files + one destination directory = multiple arguments
run cp notes/lab-hosts.txt notes/fw-rules.txt reports/
run ls -l reports

step "R2: cp with an option (-r recursive, -v verbose)"
run cp -rv notes notes_backup
run ls -l

# ---------------------------------------------------------------------------
step "R1: mv - rename a file, then move it into another directory"
run mv reports/fw-rules.txt reports/firewall-rules.txt
run mv -v reports/firewall-rules.txt reports/archive/
run ls -lR reports

# ---------------------------------------------------------------------------
step "R1: less - view a file one screen at a time"
# -F quits immediately if the file fits on one screen, -N shows line numbers.
# When stdout is not a terminal, less just prints the file, so the script never hangs.
run less -F -X -N notes/lab-hosts.txt
echo "(For the screenshot, run interactively:  less -N $SANDBOX/reports/long.log"
echo " then use Space / b / /line 30 / q to page, search and quit.)"

# ---------------------------------------------------------------------------
step "R1/R2: rm - remove files and a directory (sandbox only)"
run rm -v notes_backup/fw-rules.txt
# -r recursive, -v verbose; target is inside the sandbox
run rm -rv notes_backup
echo "(Interactive safe delete for the screenshot:  rm -i $SANDBOX/reports/lab-hosts.txt  -> answer y)"
run ls -l

# ---------------------------------------------------------------------------
step "R3: default shell vs current shell"
run echo "Default (login) shell from \$SHELL: ${SHELL:-unset}"
echo "Login shell recorded in /etc/passwd:"
run getent passwd "$(id -un)"
echo "Current shell running THIS script (\$0 / ps): $0"
run ps -p $$ -o pid,comm,args
echo "Shells installed on this system:"
run cat /etc/shells
cat <<'EOF'

To SWITCH shells interactively (type these by hand for the screenshot):
  echo $SHELL        # default shell (Kali default is /usr/bin/zsh)
  echo $0            # current shell
  bash               # start bash inside zsh
  echo $0; ps -p $$  # now shows bash
  sh                 # start dash/sh
  echo $0
  exit               # back to bash
  exit               # back to zsh
To change the DEFAULT login shell (not run by this script):
  chsh -s /bin/bash  # or: chsh -s /usr/bin/zsh ; log out/in to apply
EOF

# ---------------------------------------------------------------------------
step "R4: alias (this script's own shell only)"
# aliases are not expanded in non-interactive bash unless enabled
shopt -s expand_aliases
alias ll='ls -lah'
run alias ll
ll "$SANDBOX"
cat <<'EOF'

To make the alias permanent in my interactive shell (do by hand):
  echo "alias ll='ls -lah'" >> ~/.zshrc     # zsh (Kali default)
  echo "alias ll='ls -lah'" >> ~/.bashrc    # bash
  source ~/.zshrc                           # reload, then: ll
EOF

# ---------------------------------------------------------------------------
step "R4: customise the prompt (instructions only)"
cat <<'EOF'
bash - temporary (current session):
  PS1='\[\e[1;32m\]\u@\h\[\e[0m\]:\[\e[1;34m\]\w\[\e[0m\]\$ '
bash - plain version:
  PS1='\u@\h:\w\$ '
zsh - temporary:
  PROMPT='%F{green}%n@%m%f %F{blue}%~%f %# '
Make permanent: add the same line to the end of ~/.bashrc or ~/.zshrc, then 'source' it.
Undo: open a new terminal (temporary) or delete the line from the rc file.
EOF

step "Done - sandbox left at $SANDBOX (remove later with: rm -r ~/unix2_demo)"
