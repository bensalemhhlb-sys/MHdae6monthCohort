# Rubric 2 - Arguments

## Rubric requirement (verbatim)
> Arguments: multiple arguments to a command and an argument to an option.

## Status summary
| Sub-requirement | Status | Evidence |
|---|---|---|
| Multiple arguments to one command | ⬜ | Demo: `mkdir -p captures notes reports/archive`, `cp file1 file2 dir/` |
| Argument to an option | 🟡 | Real lab commands with option arguments: `nmap -p 22 192.168.64.3` (Wk3-5), `sudo tcpdump -i any ... -w telnet-capture.pcap` (Wk5 Day4); demo: `ps -p $$ -o pid,comm,args`, `chsh -s /bin/bash` |

## Evidence from my lab
- Week 3-5 (UTM): `nmap -p 22 192.168.64.3` -> `-p` option takes the argument `22`; result 22/tcp open ssh.
- Week 5 Day 4: `sudo tcpdump -i any -A 'tcp port 23' -w telnet-capture.pcap` -> `-i any` and `-w telnet-capture.pcap` are options with arguments.
- [Week 4, Day 3](../Network_Lab/documents/home%20lab%203-month%20project%20week%204/home%20lab%20project%20Week%204,%20Day%203.pdf): `mkdir -p ~/cybersecurity-lab/captures` (option `-p` + path argument).
These are from my Network Lab write-ups; a dedicated Unix screenshot is still needed.

## Deliverable - terminology
| Term | Meaning | Example |
|---|---|---|
| Command | The program to run | `cp` |
| Argument | What the command works on | `notes/lab-hosts.txt` |
| Multiple arguments | Several operands in one call | `mkdir -p a b c` (3 dirs), `cp f1 f2 reports/` (2 sources + 1 destination) |
| Option (flag) | Changes behaviour, starts with `-` or `--` | `-r`, `-v`, `-l` |
| Option argument | A value that belongs to an option | `-o pid,comm,args` in `ps -p $$ -o pid,comm,args`; `-s /bin/bash` in `chsh`; `-n 5` in `head -n 5 file` |

## To complete in the lab
```bash
cd ~/unix2_demo
mkdir -p lab1 lab2 lab3             # multiple arguments
ls -ld lab1 lab2 lab3               # multiple arguments again
head -n 5 reports/long.log          # option -n with argument 5
ps -p $$ -o pid,comm                # options -p and -o, each with an argument
rmdir lab1 lab2 lab3                # clean up (multiple arguments)
```

Output:
```text

```

- [ ] Screenshot: `screenshots/R2_multiple_args_and_option.png`

## Sources
- [unix2_demo.sh](unix2_demo.sh)
- [Week 4, Day 3](../Network_Lab/documents/home%20lab%203-month%20project%20week%204/home%20lab%20project%20Week%204,%20Day%203.pdf)
- [../unix_1/UNIX Commands.docx](../unix_1/UNIX%20Commands.docx)
