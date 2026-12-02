# Rubric 3 - Configure Git's global user details

## Rubric requirement (verbatim)
> Configure Git's global user details: global config of at minimum username and email.

## Status summary
| Sub-requirement | Status | Evidence |
|---|---|---|
| Global `user.name` | ✅ | `git config --global user.name` -> `Mustapha Hirch` |
| Global `user.email` | ✅ | `git config --global --list --name-only` lists `user.email` (value hidden on purpose) |
| Screenshot | ⬜ | `screenshots/R3_global_config.png` (email blurred) |

## Evidence from my lab
- The global config file (`~/.gitconfig`) on my Windows machine contains `user.name` and `user.email`.
- Commits made on this machine (`b394acc`, `4b5250d`, `10a9ac1`, `8038c04`, `a36b135`) carry the author name "Mustapha Hirch", which comes from that global setting.
- Earlier commits made on my MacBook show the author `bensalemhhlb-sys`, meaning the Mac's global `user.name` was set to my GitHub username. Both are me; the email used is the same account email.

## Deliverable - commands
```bash
git config --global user.name "Mustapha Hirch"
git config --global user.email "<my GitHub email>"   # or the private noreply address
git config --global init.defaultBranch main
git config --global --list                           # verify
git config --global --get user.name
```
Privacy tip: GitHub > Settings > Emails > "Keep my email addresses private" gives a `...@users.noreply.github.com` address; using it as `user.email` keeps my real email out of public commit history.

Recommendation: use the same `user.name` on every machine so GitHub contribution graphs and `git shortlog` show one author.

## To complete in the lab
```bash
git config --global --list
git config --show-origin --get user.name
```
- [ ] Screenshot: `R3_global_config.png` - blur the `user.email` value before saving.

## Sources
- `git config --get user.name`, `git config --global --list --name-only`, `git log` read on 2026-12-02
- [Version control course1.pdf](Version%20control%20course1.pdf) (section "Setting Git Configurations")
