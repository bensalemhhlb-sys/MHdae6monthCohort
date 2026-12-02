# Rubric 1: Set Up a Secure Development Environment

## Rubric requirement (verbatim)

> Set Up a Secure Development Environment: VS Code with security extensions incl. SonarLint and GitGuardian; Git security configuration incl. .gitignore; configuration of basic security features in a web framework; screenshots.

## Status summary

| Sub-requirement | Status | Evidence / where |
|---|---|---|
| VS Code as the development editor | 🟡 | I used VS Code for this repo's Markdown work ([`../markdown_activity/demo.md`](../markdown_activity/demo.md) references the VS Code Markdown docs). No screenshot of the editor yet |
| SonarLint (now "SonarQube for IDE") extension | ⬜ | Install steps below |
| GitGuardian extension / `ggshield` | ⬜ | Install steps below |
| Git security configuration incl. `.gitignore` | ✅ | Root [`../.gitignore`](../.gitignore) (secrets, OS junk, personal log reports, forensic images) |
| Basic security features in a web framework | 🟡 | Security headers and form controls in my portfolio contact page `website.html` (git commit `2605518`). The portfolio itself is static Jekyll ([`../docs/_config.yml`](../docs/_config.yml)). Optional Flask + Talisman demo is ⬜ |
| Screenshots | ⬜ | Checklist below → [`screenshots/`](screenshots/) |

## Evidence from my lab (real, linked)

### 1. Git security configuration: root `.gitignore` ✅

The repository now has a root [`.gitignore`](../.gitignore). Each block and the risk it closes:

| Block | Patterns | Why it is there |
|---|---|---|
| Secrets – never commit | `.env`, `*.env`, `!.env.example`, `*.pem`, `*.key` | LogSentinel reads its OpenRouter API key from a `.env` file next to the script (`load_key()`, [`logsentinel.py` L1500-1516](../tools/logsentinel/logsentinel.py#L1500-L1516)). My AI-integration notes say the `.env` "holds a live key; keep it out of Git and out of the portable zip" ([AI integration doc](../learning/_Documentation%20of%20AI%20Integration%20in%20the%20Home%20Lab.pdf)). Only the key-free `.env.example` template stays tracked. |
| OS / editor junk | `.DS_Store`, `Thumbs.db`, `__pycache__/`, `*.pyc` | I work on both macOS (UTM period) and Windows. `.DS_Store` leaks folder names, and compiled `.pyc` files are build output. |
| Personal host log reports | `tools/logsentinel/reports/` | These reports contain real Windows Event Log data from my host "Haitham". That is personal and system data that must not be published on GitHub Pages. |
| Large forensic artifacts | `*.raw`, `*.mem`, `*.lime`, `*.dd`, `*.E01`, `*.vmdk`, `*.vdi` | Memory/disk images and VM disks can hold credentials and are huge. Only hashes go in the repo. |

**Finding that led to this change (fixed):** before this root `.gitignore` existed, the repo had no rule excluding `.env`. A `.env` holding a live key could have been committed by a `git add .`. This is tracked as issue **SSD-05** in [Rubric 6](Rubric_6_Security_Documentation.md).

Earlier Git hygiene evidence: [`../project%20screenshots/`](../project%20screenshots/) includes a macOS terminal screenshot of me running `git rm --cached` to untrack a file. That is the correct way to stop tracking a file that was committed by mistake, as opposed to just deleting it.

### 2. Web security features: `website.html` (commit `2605518`) 🟡

My portfolio contact page (deleted 2026-11-18, recoverable with `git show 2605518 --stat` / `git checkout 2605518 -- <path>`) set these security headers as `<meta http-equiv>` tags (lines 9-14):

| Header | Value | Purpose | Caveat found in review |
|---|---|---|---|
| Content-Security-Policy | `default-src 'self'; script-src 'self' 'unsafe-inline' …; img-src 'self' data:; connect-src 'self'; frame-ancestors 'none'` | Restricts where scripts, styles, fonts and XHR can load from | `'unsafe-inline'` weakens XSS protection. `frame-ancestors` is **ignored in a meta tag** (WEB-03, WEB-04) |
| X-Frame-Options | `DENY` | Anti-clickjacking | Only honoured as a real HTTP header, not as a meta tag (WEB-04) |
| X-Content-Type-Options | `nosniff` | Stops MIME sniffing | Same, really needs an HTTP header |
| Referrer-Policy | `strict-origin-when-cross-origin` | Limits URL leakage to other sites | Works as meta |
| Permissions-Policy | `geolocation=(), microphone=(), camera=()` | Disables powerful browser APIs | Needs an HTTP header to be enforced |

Form controls on the same page (lines 395-450, script 505-776): an HTML5 `pattern` and length limits, a honeypot field, a `crypto.getRandomValues` session token, and client-side rate limiting. These are documented in [Rubric 2](Rubric_2_Secure_Coding_Practices.md#3b-web-form-input-validation-websitehtml-commit-2605518).

**Why only 🟡:** GitHub Pages (which serves [`../docs/`](../docs/) via Jekyll) cannot set custom HTTP response headers, so several of these meta headers have no effect. A real web framework is needed to show headers being set server-side. See the Flask task below.

## Deliverable: secure development environment configuration

### A. VS Code security extensions (to install)

| Extension | Marketplace ID | What it does | Configuration |
|---|---|---|---|
| **SonarQube for IDE** (formerly SonarLint) | `SonarSource.sonarlint-vscode` | On-the-fly static analysis for Python/JS/HTML with security hotspots (e.g. hard-coded credentials S2068, weak hashing S4790) | Works standalone. Needs a Java runtime (bundled). Enable rule set "Sonar way" |
| **GitGuardian** | `GitGuardian.gitguardian` | Scans files and commits for 350+ secret types before they reach GitHub | Sign in through the extension (GitGuardian account, free tier). Installs and uses `ggshield` |
| Python (Microsoft) | `ms-python.python` | Interpreter selection and test runner (runs `code/test_secure_auth.py`) | Select the Python 3.15 interpreter |

Recommended `settings.json` additions (workspace, `.vscode/settings.json`):

```json
{
  "files.exclude": { "**/__pycache__": true, "**/.DS_Store": true },
  "python.testing.unittestEnabled": true,
  "python.testing.unittestArgs": ["-v", "-s", "secure_software_development_1/code", "-p", "test_*.py"],
  "security.workspace.trust.enabled": true,
  "telemetry.telemetryLevel": "off"
}
```

Workspace Trust stays **on**, so VS Code opens untrusted folders (e.g. downloaded exploit code) in Restricted Mode with no tasks or debuggers auto-run.

### B. Git security configuration (applied + recommended)

| Control | Status | Command / file |
|---|---|---|
| `.gitignore` for secrets, junk, personal data, large images | ✅ applied | [`../.gitignore`](../.gitignore) |
| Keep a safe template for secrets | ✅ applied | `tools/logsentinel/.env.example` tracked, real `.env` ignored |
| Pre-commit secret scanning | ⬜ | `ggshield install --mode local` (adds a pre-commit hook) |
| Signed commits | ⬜ optional | `git config --global commit.gpgsign true` with an SSH or GPG key |
| Never commit with `git add .` blindly | practice | `git status` and `git diff --cached` before every commit |

### C. Web framework security baseline (Flask, to build)

The portfolio is a static Jekyll site, so it has no server code to configure. To show framework-level security, I will build this minimal Flask app (template below). It is not executed yet.

```python
# web_demo/app.py  (to create in a venv - not part of the repo yet)
from flask import Flask, request, render_template_string, abort
from flask_talisman import Talisman
import os, secrets

app = Flask(__name__)
app.config.update(
    SECRET_KEY=os.environ.get("FLASK_SECRET_KEY") or secrets.token_hex(32),  # never hard-coded
    SESSION_COOKIE_HTTPONLY=True, SESSION_COOKIE_SECURE=True, SESSION_COOKIE_SAMESITE="Lax",
    MAX_CONTENT_LENGTH=16 * 1024,                                           # 16 KB request cap
)
Talisman(app, force_https=False,          # lab only; True in production
         content_security_policy={"default-src": "'self'", "frame-ancestors": "'none'"},
         frame_options="DENY", referrer_policy="strict-origin-when-cross-origin")

@app.errorhandler(Exception)
def generic_error(e):                      # no stack traces to the user
    app.logger.exception("unhandled error")
    return "Something went wrong.", 500

@app.get("/hello")
def hello():
    name = request.args.get("name", "")[:50]
    return render_template_string("<p>Hello {{ n }}</p>", n=name)   # Jinja2 auto-escapes
```

## To complete in the lab

Run on the Windows host "Haitham" (VS Code) unless noted.

```powershell
# 1. Extensions (or Extensions view, search the names)
code --install-extension SonarSource.sonarlint-vscode
code --install-extension GitGuardian.gitguardian
code --list-extensions | findstr /i "sonar gitguardian"

# 2. GitGuardian CLI in a virtual environment (do not install globally)
python -m venv .venv-sec ; .\.venv-sec\Scripts\activate
pip install ggshield
ggshield auth login
ggshield secret scan repo .          # scans full history (finds secrets in old commits too)
ggshield secret scan path -r .       # scans current files

# 3. Prove .gitignore protects the secret file (no content is printed)
git check-ignore -v tools/logsentinel/.env
git status --ignored --short | findstr ".env reports"

# 4. Optional Flask demo
pip install flask flask-talisman
python web_demo/app.py
curl.exe -I http://127.0.0.1:5000/hello
```

| Step | Expected result | Actual result | Screenshot |
|---|---|---|---|
| Extensions installed | both IDs listed | | [ ] `R1_vscode_extensions.png` |
| SonarLint active on `logsentinel.py` | Problems panel shows Sonar issues | | [ ] `R1_sonarlint_problems.png` |
| `ggshield secret scan repo .` | "No secrets have been found" or a list of incidents to fix | | [ ] `R1_ggshield_scan.png` |
| `git check-ignore -v …/.env` | `.gitignore:2:.env  tools/logsentinel/.env` | | [ ] `R1_gitignore_check.png` |
| Flask headers (`curl -I`) | `Content-Security-Policy`, `X-Frame-Options: DENY`, `X-Content-Type-Options: nosniff` present | | [ ] `R1_flask_headers.png` |

If ggshield finds a secret in history: **rotate the key first** (OpenRouter dashboard → Keys → revoke). Then purge the history with `git filter-repo`. Deleting the file alone is not enough.

## Sources

- [`../.gitignore`](../.gitignore), [`../tools/logsentinel/logsentinel.py`](../tools/logsentinel/logsentinel.py), [`../tools/logsentinel/README.md`](../tools/logsentinel/README.md)
- `website.html`, git commit `2605518` (deleted from working tree 2026-11-18)
- [AI integration doc](../learning/_Documentation%20of%20AI%20Integration%20in%20the%20Home%20Lab.pdf)
- SonarSource, *SonarQube for IDE: VS Code*. GitGuardian, *ggshield documentation*. OWASP Secure Headers Project. MDN, *CSP: frame-ancestors* (not supported in `<meta>`).
