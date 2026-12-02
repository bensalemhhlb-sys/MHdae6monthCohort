# Version Control 1

**Course:** Version Control 1 (Git & GitHub) - DAE 6-month Cybersecurity Cohort, Semester 6 (11/09/26 - 12/03/26)
**Student:** Mostafa Hirch
**Repository:** https://github.com/bensalemhhlb-sys/MHdae6monthCohort (this repo; GitHub Pages site under `docs/`)

Course notes already in this folder: [Version control course1.pdf](Version%20control%20course1.pdf) (git config, init, add, commit, remote, push) and [version control course 2.pdf](version%20control%20course%202.pdf) (creating repos, PAT and `gh auth login` authentication).

The evidence below was read from the repository itself with read-only commands (`git log`, `git reflog`, `git remote -v`, `git config --get`) on 2026-12-02. My email address is configured but intentionally not shown anywhere in these documents.

## Rubric scorecard

| # | Criterion | Status | Document | Key evidence |
|---|---|---|---|---|
| 1 | Track project changes on GitHub: published project with all tracked changes over the module through Git | ✅ | [Rubric_1_Track_Changes.md](Rubric_1_Track_Changes.md) | 75 commits from 2026-07-20 to 2026-12-02 on `main`, pushed to the public GitHub repo; every course folder of the cohort is tracked |
| 2 | Validate Git operations securely: operations authenticated on Git | ✅ | [Rubric_2_Secure_Authentication.md](Rubric_2_Secure_Authentication.md) | HTTPS remote + `credential.helper = manager` (Git Credential Manager, browser/PAT sign-in); successful pushes/pulls; course notes on PAT and `gh auth login` |
| 3 | Configure Git's global user details: global config of at minimum username and email | ✅ | [Rubric_3_Global_Config.md](Rubric_3_Global_Config.md) | `git config --global` has `user.name` = "Mustapha Hirch" and `user.email` set (value hidden) |
| 4 | Commit local changes via terminal | ✅ | [Rubric_4_Terminal_Commits.md](Rubric_4_Terminal_Commits.md) | Reflog `commit:` entry for `b394acc`; terminal merge commits `10a9ac1`, `8038c04` (editor text in message), `a36b135`; macOS Terminal screenshot of `git rm --cached` |

Status key: ✅ Evidenced / 🟡 Partial / ⬜ To complete in lab.

## Remaining work (screenshots to strengthen the evidence)

- [ ] `screenshots/R1_github_commits.png` - GitHub > repo > Commits page (or Insights > Contributors graph)
- [ ] `screenshots/R1_git_log_graph.png` - `git log --oneline --graph --decorate -20`
- [ ] `screenshots/R2_git_push_auth.png` - `git push` succeeding (Git Credential Manager / browser sign-in if prompted)
- [ ] `screenshots/R2_credential_helper.png` - `git config --get credential.helper` and `git remote -v`
- [ ] `screenshots/R3_global_config.png` - `git config --global --list` with the **email blurred**
- [ ] `screenshots/R4_terminal_commit.png` - `git status`, `git add`, `git commit -m "..."` in the terminal
- [ ] Push the 4 local commits currently waiting (`main...origin/main [ahead 4]` on 2026-12-02)
- [ ] Optional clean-up: stop tracking the 22 `.DS_Store` files (see Rubric 1 recommendations)
