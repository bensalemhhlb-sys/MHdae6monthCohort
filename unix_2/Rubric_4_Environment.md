# Rubric 4 - Environment

## Rubric requirement (verbatim)
> Environment: create an alias and customize the terminal prompt.

## Status summary
| Sub-requirement | Status | Command |
|---|---|---|
| Create an alias | ⬜ | `alias ll='ls -lah'` (persist in `~/.zshrc` / `~/.bashrc`) |
| Customize the terminal prompt | ⬜ | zsh `PROMPT=...`, bash `PS1=...` |

## Evidence from my lab
None saved yet. The demo script ([unix2_demo.sh](unix2_demo.sh)) creates the alias inside its own shell and prints the prompt commands; the screenshots must come from my interactive Kali terminal.

## Deliverable - concepts and commands
- **Alias**: a shortcut name for a longer command. Defined in the current shell with `alias`; lost when the terminal closes unless added to the shell's rc file (`~/.zshrc` for zsh, `~/.bashrc` for bash). List with `alias`, remove with `unalias ll`.
- **Prompt**: controlled by `PROMPT` (or `PS1`) in zsh and `PS1` in bash.

| Shell | Temporary | Permanent |
|---|---|---|
| zsh (Kali default) | `PROMPT='%F{green}%n@%m%f %F{blue}%~%f %# '` | add the line to `~/.zshrc`, `source ~/.zshrc` |
| bash | `PS1='\[\e[1;32m\]\u@\h\[\e[0m\]:\[\e[1;34m\]\w\[\e[0m\]\$ '` | add the line to `~/.bashrc`, `source ~/.bashrc` |

Prompt codes: zsh `%n` user, `%m` host, `%~` directory, `%#` `#` for root / `%` otherwise; bash `\u` user, `\h` host, `\w` directory, `\$` `#` for root / `$` otherwise. Showing user and host in the prompt is a useful security habit: I can see at a glance whether I am root and which VM (Kali vs Ubuntu) I am on.

Useful security aliases I may add: `alias rm='rm -i'`, `alias myip='ip -br addr'`, `alias ports='sudo ss -tulpn'`.

## To complete in the lab
```bash
# Alias (zsh)
alias ll='ls -lah'
ll ~/unix2_demo
alias                                   # shows ll
cp ~/.zshrc ~/.zshrc.bak                # backup first
echo "alias ll='ls -lah'" >> ~/.zshrc
source ~/.zshrc && ll

# Prompt (zsh, temporary)
PROMPT='%F{green}%n@%m%f %F{blue}%~%f %# '

# Prompt (bash)
bash
PS1='\[\e[1;32m\]\u@\h\[\e[0m\]:\[\e[1;34m\]\w\[\e[0m\]\$ '
exit
# Undo the permanent change if wanted: cp ~/.zshrc.bak ~/.zshrc
```

Output - alias:
```text

```

Output - custom prompt (screenshot is better, colours do not copy):
```text

```

- [ ] Screenshot: `screenshots/R4_alias.png`
- [ ] Screenshot: `screenshots/R4_custom_prompt.png`

## Sources
- [unix2_demo.sh](unix2_demo.sh) (steps R4)
- [../unix_1/UNIX Commands.docx](../unix_1/UNIX%20Commands.docx)
