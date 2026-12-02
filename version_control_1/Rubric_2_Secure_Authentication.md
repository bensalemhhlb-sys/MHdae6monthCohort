# Rubric 2 - Validate Git operations securely

## Rubric requirement (verbatim)
> Validate Git operations securely: operations authenticated on Git.

## Status summary
| Sub-requirement | Status | Evidence |
|---|---|---|
| Remote uses an encrypted transport | ✅ | `git remote -v` -> `https://github.com/bensalemhhlb-sys/MHdae6monthCohort.git` (fetch/push) |
| Authenticated push/pull | ✅ | `git config --get credential.helper` -> `manager` (Git Credential Manager); 73 commits made outside the web editor reached GitHub, which requires an authenticated push |
| Learned PAT / `gh auth login` | ✅ | [version control course 2.pdf](version%20control%20course%202.pdf) |
| Screenshot of an authenticated push | ⬜ | `screenshots/R2_git_push_auth.png` |

## Evidence from my lab
- Remote: HTTPS to GitHub (TLS-encrypted).
- Credential helper: **Git Credential Manager** (`manager`). On the first push it opens a browser window to sign in to GitHub (OAuth) or accepts a Personal Access Token, then stores the token in the Windows Credential Manager, so no password is typed or saved in plain text.
- GitHub no longer accepts account passwords for Git over HTTPS, so every successful push in the history was authenticated with a token. On my MacBook I followed the course notes (PAT used as the password, or `gh auth login`).
- `git reflog` shows the clone from `https://github.com/bensalemhhlb-sys/MHdae6monthCohort.git` and `pull` merges on 2026-12-02 - all authenticated network operations.
- Signed commits: none yet (`git log --format=%G?` shows `N` for local commits; the 2 web-editor commits are GitHub-signed).

## Deliverable - secure Git practice
| Control | What I do |
|---|---|
| Transport | HTTPS remote (or SSH) - never `git://` or `http://` |
| Credential storage | Git Credential Manager / OS keychain, not `credential.helper store` (plain text file) |
| Tokens | Fine-grained PAT, only `Contents: read/write` on this repo, expiry 90 days; never paste a token into a file or commit |
| Account | 2FA enabled on GitHub |
| Secrets in repo | `.gitignore` blocks `.env`, `*.pem`, `*.key`; check `git status` before each commit |
| Verification | `gh auth status` and successful `git push` |

Optional hardening:
```bash
# SSH key instead of HTTPS token
ssh-keygen -t ed25519 -C "github-lab"
gh ssh-key add ~/.ssh/id_ed25519.pub        # or paste in GitHub > Settings > SSH keys
git remote set-url origin git@github.com:bensalemhhlb-sys/MHdae6monthCohort.git
ssh -T git@github.com

# Sign commits with the same SSH key
git config --global gpg.format ssh
git config --global user.signingkey ~/.ssh/id_ed25519.pub
git config --global commit.gpgsign true      # GitHub then shows "Verified"
```

## To complete in the lab
```bash
git remote -v
git config --get credential.helper
gh auth status            # if GitHub CLI is installed
git push                  # shows the sign-in prompt the first time, then "main -> main"
```
- [ ] Screenshot: `R2_credential_helper.png`
- [ ] Screenshot: `R2_git_push_auth.png` (blur any token or email if visible)

## Sources
- `git remote -v`, `git config --get credential.helper`, `git reflog` read on 2026-12-02
- [version control course 2.pdf](version%20control%20course%202.pdf)
