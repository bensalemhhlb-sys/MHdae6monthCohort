# Rubric 3 - Kernels and Shells

## Rubric requirement (verbatim)
> Kernels and Shells: access the default shell, access the current shell and switch to another shell.

## Status summary
| Sub-requirement | Status | Command |
|---|---|---|
| Access the default shell | ⬜ | `echo $SHELL`, `getent passwd $USER` |
| Access the current shell | ⬜ | `echo $0`, `ps -p $$` |
| Switch to another shell | ⬜ | `bash`, `sh`, `exit`; permanent: `chsh -s /bin/bash` |

## Evidence from my lab
- Unix 1 notes ([UNIX Commands.docx](../unix_1/UNIX%20Commands.docx)) cover "To determine your default shell, type `echo $SHELL`" and changing it with `chsh`.
- Kernel context from my lab: Kali kernel `6.19.14+kali-amd64` appeared in my Digital Forensics 1 module build error (`/lib/modules/6.19.14+kali-amd64/build: No such file or directory`, fixed with `sudo apt install linux-headers-$(uname -r)`). `uname -r` prints this kernel version.
- No shell-switching output has been saved yet.

## Deliverable - concepts
- **Kernel**: the core of the OS (Linux on Kali) that manages CPU, memory, devices and processes. Users do not talk to it directly; check it with `uname -a` / `uname -r`.
- **Shell**: the command interpreter between me and the kernel. Kali ships **zsh** as the default since 2020.4, with bash and dash (`sh`) also installed (`cat /etc/shells`).
- **Default shell** = the login shell stored in `/etc/passwd` and in `$SHELL`. It does not change when I start another shell.
- **Current shell** = the process I am typing into now: `echo $0` or `ps -p $$` (`$$` = PID of the current shell).
- **Switching**: typing `bash` starts a child bash inside zsh; `exit` returns to the parent. `chsh -s /bin/bash` changes the default for future logins (log out/in).

## To complete in the lab
```bash
uname -r                 # kernel version
cat /etc/shells          # installed shells
echo $SHELL              # default shell  (expected on Kali: /usr/bin/zsh)
echo $0                  # current shell
ps -p $$                 # current shell process
bash                     # switch to bash
echo $0; ps -p $$
sh                       # switch to sh (dash)
echo $0
exit                     # back to bash
exit                     # back to zsh
echo $0
# optional, permanent (then log out/in), and switch back afterwards:
# chsh -s /bin/bash      ...   chsh -s /usr/bin/zsh
```

Output - default and current shell:
```text

```

Output - switching shells:
```text

```

- [ ] Screenshot: `screenshots/R3_default_current_shell.png`
- [ ] Screenshot: `screenshots/R3_switch_shell.png`

## Sources
- [../unix_1/UNIX Commands.docx](../unix_1/UNIX%20Commands.docx)
- [../unix_1/Essential Unix Commands.pdf](../unix_1/Essential%20Unix%20Commands.pdf)
- [unix2_demo.sh](unix2_demo.sh) (step R3)
