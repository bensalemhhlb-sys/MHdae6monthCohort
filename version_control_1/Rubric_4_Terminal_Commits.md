# Rubric 4 - Commit local changes via terminal

## Rubric requirement (verbatim)
> Commit local changes via terminal.

## Status summary
| Sub-requirement | Status | Evidence |
|---|---|---|
| Local commit made with `git commit` in a terminal | ✅ | `git reflog`: `b394acc HEAD@{...}: commit: add file to learning folder` |
| Terminal merges (`git pull`) | ✅ | Merge commits `10a9ac1`, `8038c04`, `a36b135` on 2026-12-02 (`pull: Merge made by the 'ort' strategy`) |
| Terminal usage screenshot | ✅ | [macOS Terminal: `git rm --cached`](../project%20screenshots/Screenshot%202026-09-03%20at%2011.40.14%E2%80%AFAM.png) (2026-09-03) |
| Fresh screenshot of add/commit/push | ⬜ | `screenshots/R4_terminal_commit.png` |

## Evidence from my lab
- **Reflog** (local record of what my terminal did on this machine): `clone: from https://github.com/bensalemhhlb-sys/MHdae6monthCohort.git` -> `commit: add file to learning folder` (`b394acc`) -> `pull: Merge made by the 'ort' strategy` (`10a9ac1`, `8038c04`, `a36b135`).
- **Merge `8038c04`**: its message still contains the line "Please enter a commit message to explain why this merge is necessary," - text from the editor Git opens in the terminal during `git pull`. It shows the merge was done at the command line (and that the editor template was saved instead of being replaced).
- **Screenshot 2026-09-03**: macOS Terminal on `DAEDMAC1002` running `git rm --cached Desktop/MHdae6monthCohort` inside the repo (removing an accidentally nested folder from the index).
- 73 of 75 commits were made with Git locally (only 2 came from the GitHub web editor).

## Deliverable - terminal workflow
```bash
cd ~/OneDrive/Desktop/MHdae6monthCohort/MHdae6monthCohort
git pull                              # get changes from my other machine first
git status                            # what changed?
git add version_control_1/            # stage
git commit -m "Add Version Control 1 rubric documentation"
git log --oneline -3                  # confirm
git push                              # publish (authenticated, see Rubric 2)
```
Tips learned from my history:
- To avoid editor boilerplate in merge messages, either edit the message before saving, or use `git pull --no-edit` (default message) / `git pull --rebase` (no merge commit).
- Write messages in the imperative and keep the first line under ~50 characters.

## To complete in the lab
- [ ] Run the workflow above for the next change and take `R4_terminal_commit.png` showing `git add`, `git commit -m`, `git log --oneline -3` and the `git push` result.
- [ ] Optional: `git reflog -10` screenshot.

## Sources
- `git reflog`, `git log`, `git show -s 8038c04` read on 2026-12-02
- [../project screenshots/Screenshot 2026-09-03 at 11.40.14 AM.png](../project%20screenshots/Screenshot%202026-09-03%20at%2011.40.14%E2%80%AFAM.png)
- [Version control course1.pdf](Version%20control%20course1.pdf)
