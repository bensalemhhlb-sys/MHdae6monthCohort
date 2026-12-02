# Rubric 1 - Commands

## Rubric requirement (verbatim)
> Commands: use of cp, mkdir, less, mv, rm.

## Status summary
| Command | Status | Evidence / where to get it |
|---|---|---|
| `mkdir` | 🟡 | Wk4 Day2 drill: `mkdir ~/cybersecurity-practice`; Wk4 Day3: `mkdir -p ~/cybersecurity-lab/captures` (planned commands, no saved output) |
| `cp` | ⬜ | Listed in the Wk4 Day2 drill table; run demo step "cp" |
| `less` | ⬜ | Listed in the Wk4 Day2 drill table ("View files: cat, less"); run interactively |
| `mv` | ⬜ | Listed in the Wk4 Day2 drill table; run demo step "mv" |
| `rm` | ⬜ | Listed in the Wk4 Day2 drill table; run demo step "rm" |

## Evidence from my lab
- [Home Lab Project Week 4 Day 2](../Network_Lab/documents/home%20lab%203-month%20project%20week%204/Home%20Lab%20Project%20Week%204%20Day%202.pdf) - Kali CLI practice table (pwd, ls -la, cd, mkdir, touch, cp, mv, rm, cat, less, find, grep) and the exercise `mkdir ~/cybersecurity-practice`, `touch notes.txt`, `cat notes.txt`. This is my practice plan; it does not contain terminal output.
- [Home Lab Project Week 4, Day 3](../Network_Lab/documents/home%20lab%203-month%20project%20week%204/home%20lab%20project%20Week%204,%20Day%203.pdf) - `mkdir -p ~/cybersecurity-lab/captures` to store Wireshark captures.
- Unix 1 reference sheets: [Essential Unix Commands.pdf](../unix_1/Essential%20Unix%20Commands.pdf), [UNIX Commands.docx](../unix_1/UNIX%20Commands.docx).

## Deliverable - what each command does
| Command | Purpose | Example I use (sandbox `~/unix2_demo`) |
|---|---|---|
| `mkdir` | Make directories | `mkdir -p captures notes reports/archive` |
| `cp` | Copy files/directories | `cp notes/lab-hosts.txt notes/fw-rules.txt reports/`, `cp -rv notes notes_backup` |
| `less` | Page through a file without loading it all (Space = next page, b = back, /text = search, q = quit) | `less -N reports/long.log` |
| `mv` | Move or rename | `mv reports/fw-rules.txt reports/firewall-rules.txt` then `mv -v reports/firewall-rules.txt reports/archive/` |
| `rm` | Remove files (`-r` directories, `-i` ask first) | `rm -i reports/lab-hosts.txt`, `rm -rv notes_backup` |

Security habits: use `rm -i` (or `ls` the target first) before deleting, never `rm -rf` on a variable that could be empty, and use `less` rather than `cat` for large log files so the terminal is not flooded.

## To complete in the lab
Run on Kali:
```bash
./unix2_demo.sh | tee ~/unix2_demo_output.txt
less -N ~/unix2_demo/reports/long.log      # interactive: Space, /line 30, q
rm -i ~/unix2_demo/reports/lab-hosts.txt   # answer y
```

Output - mkdir / cp / mv / rm (paste from `~/unix2_demo_output.txt`):
```text

```

Output - less (describe what was shown, or screenshot):
```text

```

- [ ] Screenshot: `screenshots/R1_mkdir_cp_mv_rm.png`
- [ ] Screenshot: `screenshots/R1_less.png`

## Sources
- [unix2_demo.sh](unix2_demo.sh)
- [../unix_1/Essential Unix Commands.pdf](../unix_1/Essential%20Unix%20Commands.pdf)
- [Home Lab Week 4 Day 2](../Network_Lab/documents/home%20lab%203-month%20project%20week%204/Home%20Lab%20Project%20Week%204%20Day%202.pdf)
