# Rubric 1 - Track project changes on GitHub

## Rubric requirement (verbatim)
> Track project changes on GitHub: published project with all tracked changes over the module through Git.

## Status summary
| Sub-requirement | Status | Evidence |
|---|---|---|
| Project published on GitHub | ✅ | `origin` = https://github.com/bensalemhhlb-sys/MHdae6monthCohort.git; GitHub Pages portfolio in [../docs/](../docs/) |
| Changes tracked through Git over the module | ✅ | 75 commits, 2026-07-20 -> 2026-12-02, on branch `main` |
| Screenshot of GitHub commit history | ⬜ | `screenshots/R1_github_commits.png` |

## Evidence from my lab
Read-only output of `git log` on 2026-12-02 (13:47 local time).

**Commits per month**

| Month | Commits | What I was working on |
|---|---|---|
| 2026-07 | 10 | Repo setup, semester 2 folder, 3-month home lab project |
| 2026-08 | 22 | GitHub Pages portfolio (`docs/`), scope documents, unix_1, version_control_1, cybersecurity_basics_1, network_security_1 |
| 2026-09 | 12 | Command line work, project screenshots, penetration testing rubrics, home lab weeks 5-6 |
| 2026-10 | 13 | Home lab weeks 7-10, ethical hacking, pen testing, digital forensics |
| 2026-11 | 12 | Network security 2, home lab weeks 11-12, learning folder |
| 2026-12 | 6 | Design work and merges from the terminal |
| **Total** | **75** | |

Authors: 69 commits as `bensalemhhlb-sys` (my GitHub username), 5 as `Mustapha Hirch` (my current global `user.name`), 1 initial commit under an older author name. 2 commits (`5221341`, `bd1e69a`) were made in the GitHub web editor (committer "GitHub"); all the others were made with Git on my computer and pushed.

**Representative commits**

| Hash | Date | Message |
|---|---|---|
| `cba1355` | 2026-07-20 | add files to each folder to have folders show on GitHub (first commit) |
| `7c309e2` | 2026-07-30 | add my 3-month project |
| `a70e2f9` | 2026-08-11 | add docs folder with index and config file to setup Github pages |
| `3d547dc` | 2026-08-20 | Fix baseurl for GitHub Pages links |
| `2f50b66` | 2026-08-25 | add files to version_control_1 |
| `2605518` | 2026-09-03 | Command Line Commands |
| `fd591cc` | 2026-09-28 | add rubric 1,2,3,4,5,6 to penetration Testing course 1 |
| `af7d786` | 2026-10-21 | complete ethical hacking |
| `96893d1` | 2026-11-05 | add files to network_security_2, rubric 4,5 |
| `b394acc` | 2026-11-30 | add file to learning folder |
| `8038c04` | 2026-12-02 | Merge branch 'main' of https://github.com/bensalemhhlb-sys/MHdae6monthCohort |

## Deliverable - how I track the project
1. Work in the course folder, then `git status` to see what changed.
2. `git add <files>` (or `git add .`) to stage, `git commit -m "message"` to record.
3. `git pull` to merge changes I made from my other machine (MacBook vs Windows), then `git push` to publish to GitHub.
4. GitHub shows the full history (Commits page, Insights > Contributors) and serves `docs/` as my portfolio site.

**Recommendations (from reviewing my own history)**
- Commit messages: use the imperative and say *what* and *why*, e.g. `Add Week 11 Day 1 firewall verification notes` instead of `test` or `add files`. Avoid "undo the changes" style messages; use `git revert <hash>` so the history explains itself.
- `.DS_Store`: 22 macOS `.DS_Store` files are tracked (e.g. changed in `2605518`). `.DS_Store` is now in [../.gitignore](../.gitignore); to stop tracking the existing ones (keeps the local files):
  ```bash
  git ls-files -z '*.DS_Store' | xargs -0 git rm --cached
  git commit -m "Stop tracking .DS_Store files"
  ```
- Never commit secrets: `.env`, `*.pem`, `*.key` are already ignored in `.gitignore`.
- Commit smaller, more frequent changes so each commit matches one task.

## To complete in the lab
```bash
git log --oneline --graph --decorate -20
git log --format='%ad' --date=format:%Y-%m | sort | uniq -c   # commits per month
git rev-list --count HEAD
```
- [ ] Screenshot: `R1_git_log_graph.png`
- [ ] Screenshot: `R1_github_commits.png` - https://github.com/bensalemhhlb-sys/MHdae6monthCohort/commits/main (or Insights > Contributors)

## Sources
- Repository history (`git log`, `git rev-list --count HEAD`) read on 2026-12-02
- [Version control course1.pdf](Version%20control%20course1.pdf)
- [../.gitignore](../.gitignore)
