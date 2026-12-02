# Unix 2

**Course:** Unix 2 - DAE 6-month Cybersecurity Cohort, Semester 6 (11/09/26 - 12/03/26)
**Student:** Mostafa Hirch
**Lab machine:** Kali Linux VM in VirtualBox on my Windows host (Kali's default login shell is **zsh**; bash and sh are also installed).

This folder holds one document per rubric criterion plus a safe practice script, [unix2_demo.sh](unix2_demo.sh), that I run on Kali to produce the terminal evidence.

## Rubric scorecard

| # | Criterion | Status | Document | Key evidence |
|---|---|---|---|---|
| 1 | Commands: use of cp, mkdir, less, mv, rm | 🟡 Partial | [Rubric_1_Commands.md](Rubric_1_Commands.md) | Wk4 Day2 CLI drill lists all five commands and `mkdir ~/cybersecurity-practice`; Unix 1 reference sheets. No saved terminal output for cp/less/mv/rm yet |
| 2 | Arguments: multiple arguments to a command and an argument to an option | 🟡 Partial | [Rubric_2_Arguments.md](Rubric_2_Arguments.md) | Wk4 Day3 `mkdir -p ~/cybersecurity-lab/captures` (option); Nmap work uses option arguments (e.g. `nmap -p 22 192.168.64.3`). Dedicated demo still to run |
| 3 | Kernels and Shells: access default shell, current shell, switch shell | ⬜ To complete in lab | [Rubric_3_Kernels_and_Shells.md](Rubric_3_Kernels_and_Shells.md) | Unix 1 notes cover `echo $SHELL` and `chsh`; no executed output yet |
| 4 | Environment: create an alias and customize the prompt | ⬜ To complete in lab | [Rubric_4_Environment.md](Rubric_4_Environment.md) | Commands drafted for zsh and bash; not yet executed |

Status key: ✅ Evidenced / 🟡 Partial / ⬜ To complete in lab.

## How to run the demo on Kali

```bash
# copy unix2_demo.sh into the Kali VM (shared folder, git pull, or paste), then:
cd ~/MHdae6monthCohort/unix_2          # or wherever the file is
chmod +x unix2_demo.sh
bash -n unix2_demo.sh                  # syntax check (passed on 2026-12-02)
./unix2_demo.sh | tee ~/unix2_demo_output.txt
```

The script only works inside `~/unix2_demo`, uses `set -euo pipefail`, and only **prints** the instructions for `chsh` and for editing `~/.zshrc` / `~/.bashrc`. Interactive items (`less`, switching shells, alias, prompt) must be typed by hand for the screenshots.

## Remaining lab work

- [ ] Run `./unix2_demo.sh` on Kali and save `~/unix2_demo_output.txt` (paste the relevant parts into each Rubric doc's output blocks)
- [ ] Screenshot: `screenshots/R1_mkdir_cp_mv_rm.png`
- [ ] Screenshot: `screenshots/R1_less.png` (interactive `less -N`)
- [ ] Screenshot: `screenshots/R2_multiple_args_and_option.png`
- [ ] Screenshot: `screenshots/R3_default_current_shell.png` (`echo $SHELL`, `echo $0`, `ps -p $$`)
- [ ] Screenshot: `screenshots/R3_switch_shell.png` (zsh -> bash -> sh -> exit)
- [ ] Screenshot: `screenshots/R4_alias.png`
- [ ] Screenshot: `screenshots/R4_custom_prompt.png`
- [ ] Update the statuses above to ✅ once the screenshots are in `screenshots/`
