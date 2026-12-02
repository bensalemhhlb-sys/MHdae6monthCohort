# Rubric 6: Produce Security Documentation and Reporting

## Rubric requirement (verbatim)

> Produce Security Documentation and Reporting: comprehensive security issue reports, documentation of test cases and test results, and a detailed vulnerability assessment report. Proper documentation templates followed; evidence.

## Status summary

| Sub-requirement | Status | Evidence |
|---|---|---|
| Comprehensive security issue reports | ✅ | 14 filled reports SIR-001 … SIR-014 below, one per review finding, in the [issue report template](templates/Security_Issue_Report_Template.md) format |
| Test cases and test results documented | ✅ | 22 executed unit tests ([run log](code/test_run_2026-12-02.log), 22/22 passed) and the LogSentinel test campaign ([TEST-RESULTS](../tools/logsentinel/TEST-RESULTS.md)). DVWA tests planned ⬜ |
| Detailed vulnerability assessment report | 🟡 | [Rubric 4](Rubric_4_Vulnerability_Assessment.md): code-level findings complete, DVWA results pending |
| Proper documentation templates followed | ✅ | [`templates/`](templates/): issue report, test case, vulnerability report |
| Evidence | 🟡 | Real execution log, file:line references, test log. DVWA screenshots ⬜ |

## Evidence from my lab (real, linked)

### Report index (every report in this folder)

| Document | Type | Content | Status |
|---|---|---|---|
| [README.md](README.md) | Scorecard | Rubric status, remaining lab work | ✅ |
| [Rubric_1_Secure_Dev_Environment.md](Rubric_1_Secure_Dev_Environment.md) | Configuration report | `.gitignore`, web headers, VS Code extension plan | 🟡 |
| [Rubric_2_Secure_Coding_Practices.md](Rubric_2_Secure_Coding_Practices.md) | Code documentation | Validation, encoding, error handling, auth module | ✅ |
| [Rubric_3_Code_Analysis_and_Testing.md](Rubric_3_Code_Analysis_and_Testing.md) | Code review + test report | ASVS-lite checklist, 14 findings, 22 tests, static checks | 🟡 (SAST tool run ⬜) |
| [Rubric_4_Vulnerability_Assessment.md](Rubric_4_Vulnerability_Assessment.md) | Vulnerability assessment report | 12 OWASP-mapped code findings, DVWA SQLi/XSS test plan | 🟡 |
| [Rubric_5_Security_Best_Practices.md](Rubric_5_Security_Best_Practices.md) | Secure coding standard | SC-01 … SC-12, measure → purpose table, config checklist | ✅ |
| Rubric_6_Security_Documentation.md (this file) | Issue reports + index | SIR-001 … SIR-014, test summary | 🟡 |
| [code/secure_auth.py](code/secure_auth.py) | Source | Auth module (scrypt, policy, lockout) | ✅ |
| [code/test_secure_auth.py](code/test_secure_auth.py) | Test code | 22 unittest cases | ✅ |
| [code/test_run_2026-12-02.log](code/test_run_2026-12-02.log) | Execution log | Real run, 2026-12-02, `OK` | ✅ |
| [../tools/logsentinel/TEST-RESULTS.md](../tools/logsentinel/TEST-RESULTS.md) | Test report | LogSentinel test run 2026-11-05 (synthetic data), 6 bugs fixed | ✅ |
| [templates/Security_Issue_Report_Template.md](templates/Security_Issue_Report_Template.md) | Template | SIR format + severity guide | ✅ |
| [templates/Security_Test_Case_Template.md](templates/Security_Test_Case_Template.md) | Template | Test case format | ✅ |
| [templates/Vulnerability_Report_Template.md](templates/Vulnerability_Report_Template.md) | Template | Full VA report structure | ✅ |
| [screenshots/](screenshots/README.md) | Evidence folder | `R<n>_<desc>.png` (empty until the lab tasks are done) | ⬜ |

### Issue register

| SIR | Review ID | Title | OWASP 2021 | Severity | Status |
|---|---|---|---|---|---|
| SIR-001 | PY-01 | Hard-coded credentials, unlimited retries | A07 | High | Open (superseded) |
| SIR-002 | WEB-03 | CSP allows `'unsafe-inline'` scripts | A05 | Medium | Open |
| SIR-003 | WEB-04 | Security headers as `<meta>` are ignored | A05 | Medium | Open |
| SIR-004 | WEB-05 | Form protections client-side only | A04 | Medium | Open |
| SIR-005 | LS-03 | `.env` with live key not git-ignored (also cited as **SSD-05** in Rubric 1) | A05 | Medium | **Fixed** |
| SIR-006 | LS-07 | Real-log reports could be committed | A01 | Medium | **Fixed** |
| SIR-007 | LS-02 | API key accepted on the command line | A07 / A02 | Medium | Mitigated |
| SIR-008 | WEB-01 | `sanitize()` reverses its own encoding | A03 | Low | Open |
| SIR-009 | WEB-02 | `innerHTML` sink | A03 | Info | Open |
| SIR-010 | LS-05 | Report has inline script, no CSP | A05 | Low | Open |
| SIR-011 | LS-01 | Exceptions silently swallowed | A09 | Low | Open |
| SIR-012 | LS-06 | Usernames/hostnames not redacted before AI call | A04 | Low | Open |
| SIR-013 | LS-04 | PowerShell `-ExecutionPolicy Bypass` | A05 | Info | Accepted risk |
| SIR-014 | PY-02 | Syntax error / NameError in practice script | — | Info | Open |

Counts: 0 Critical · 1 High · 6 Medium · 4 Low · 3 Info. 2 fixed, 1 mitigated, 1 accepted, 10 open (5 of them in `website.html`, which is not deployed).

## Deliverable: filled security issue reports

### Filled security issue reports

All reports: found by manual code review (ASVS-lite checklist, [Rubric 3](Rubric_3_Code_Analysis_and_Testing.md#findings)), reported by Mostafa Hirch, owner Mostafa Hirch. Line numbers verified 2026-12-02. Reproduce steps and full remediation text are in [Rubric 4](Rubric_4_Vulnerability_Assessment.md#part-a-code-level-findings-mapped-to-owasp-top-10-2021-).

#### SIR-001: Hard-coded credentials and unlimited login retries

| Field | Value |
|---|---|
| Review ID / location | PY-01 · [`python_1/home_destiny_guru.py`](../python_1/home_destiny_guru.py) L4-5, L12 |
| Category | A07 Identification and Authentication Failures · CWE-798, CWE-307 |
| Severity | High (if deployed): credential readable by anyone with repo access, no brute-force limit |
| Status | Open in the practice file. Superseded by [`code/secure_auth.py`](code/secure_auth.py) |

**Description.** Username and password are string literals, compared in plaintext with `!=` in an unlimited loop. The password is intentionally not reproduced.
**Reproduce.** `grep -n "correct_password" python_1/home_destiny_guru.py | cut -d: -f1` → lines 5 and 12 (value not printed).
**Remediation.** Remove the literal; use salted scrypt hashes, constant-time compare and lockout (SC-01, SC-07, SC-08).
**Verification of fix.** Replacement module tested: P03, N07, E09 passed on 2026-12-02 ([log](code/test_run_2026-12-02.log)). Removal of the literal from the practice file: not done yet.

#### SIR-002: CSP allows inline scripts

| Field | Value |
|---|---|
| Review ID / location | WEB-03 · `website.html` L9-10 (commit `2605518`) |
| Category | A05 Security Misconfiguration · CWE-693 |
| Severity | Medium: removes the main XSS safety net |
| Status | Open (file not deployed) |

**Description.** `script-src 'self' 'unsafe-inline'` lets any injected inline script run.
**Remediation.** Move the `<script>` block (L507-777) to `main.js`, set `script-src 'self'` or use a hash/nonce.
**Verification of fix.** Pending.

#### SIR-003: Security headers delivered as `<meta>` are ignored

| Field | Value |
|---|---|
| Review ID / location | WEB-04 · `website.html` L9-14 |
| Category | A05 Security Misconfiguration · CWE-1021 |
| Severity | Medium: no effective clickjacking protection despite appearances |
| Status | Open |

**Description.** `frame-ancestors`, `X-Frame-Options`, `X-Content-Type-Options` and `Permissions-Policy` only work as HTTP response headers.
**Reproduce.** Serve the file locally and run `curl.exe -I` on it: the headers are absent.
**Remediation.** Send them from a server (Flask/Talisman, Netlify `_headers`, Cloudflare).
**Verification of fix.** Pending (Rubric 1 Flask task, `R1_flask_headers.png`).

#### SIR-004: Form protections enforced only in the browser

| Field | Value |
|---|---|
| Review ID / location | WEB-05 · `website.html` L511-517, L531-540, L700-731 |
| Category | A04 Insecure Design · CWE-602 |
| Severity | Medium: all checks bypassable with curl once a backend exists |
| Status | Open (no backend yet; send is simulated at L731) |

**Remediation.** Repeat validation, rate limiting and CSRF token checks server-side.
**Verification of fix.** Pending.

#### SIR-005: `.env` with a live API key was not excluded from Git (SSD-05)

| Field | Value |
|---|---|
| Review ID / location | LS-03 · `tools/logsentinel/.env`, read by [`load_key()` L1500-1516](../tools/logsentinel/logsentinel.py#L1500-L1516) |
| Category | A05 Security Misconfiguration · CWE-538 |
| Severity | Medium: one `git add .` away from publishing a paid API key |
| Status | **Fixed**: root [`.gitignore`](../.gitignore) L2-4 (`.env`, `*.env`, `!.env.example`) |

**Description.** Before the root `.gitignore` existed, no rule excluded the `.env` next to LogSentinel.
**Verification of fix.** To run: `git check-ignore -v tools/logsentinel/.env` (expect `.gitignore:2`) and `ggshield secret scan repo .` for history. Results not recorded yet (Rubric 1, `R1_gitignore_check.png`, `R1_ggshield_scan.png`).

#### SIR-006: Reports containing real host logs could be committed

| Field | Value |
|---|---|
| Review ID / location | LS-07 · `tools/logsentinel/reports/` |
| Category | A01 Broken Access Control (sensitive data exposure) · CWE-200 |
| Severity | Medium: personal system data on a public GitHub Pages repo |
| Status | **Fixed**: [`.gitignore`](../.gitignore) L15 |

**Verification of fix.** `git check-ignore -v tools/logsentinel/reports/x.html` → expect `.gitignore:15`. Not yet screenshotted.

#### SIR-007: API key accepted as a command-line argument

| Field | Value |
|---|---|
| Review ID / location | LS-02 · [`logsentinel.py` L1934](../tools/logsentinel/logsentinel.py#L1934), [L1501-1502](../tools/logsentinel/logsentinel.py#L1501-L1502) |
| Category | A07 / A02 · CWE-214 |
| Severity | Medium: key in shell history and process list |
| Status | Mitigated (help text recommends env var / `.env`), open |

**Remediation.** Warn when `--api-key` is used, or remove the flag.

#### SIR-008: `sanitize()` reverses its own HTML encoding

| Field | Value |
|---|---|
| Review ID / location | WEB-01 · `website.html` L520-527 |
| Category | A03 Injection (XSS) · CWE-116, CWE-79 |
| Severity | Low: output is not currently written to the DOM |
| Status | Open |

**Remediation.** Validate raw input; encode only at output (`textContent`).

#### SIR-009: `innerHTML` sink in the terminal animation

| Field | Value |
|---|---|
| Review ID / location | WEB-02 · `website.html` L641 |
| Category | A03 Injection (XSS) · CWE-79 |
| Severity | Info: array is hard-coded today |
| Status | Open |

**Remediation.** `textContent` + CSS classes.

#### SIR-010: LogSentinel HTML report has no Content-Security-Policy

| Field | Value |
|---|---|
| Review ID / location | LS-05 · [`render()` L1884-1890](../tools/logsentinel/logsentinel.py#L1884-L1890) |
| Category | A05 Security Misconfiguration · CWE-693 |
| Severity | Low: all values already pass through `esc()` |
| Status | Open |

**Remediation.** Hash-based CSP meta tag in the report head.

#### SIR-011: Exceptions silently swallowed

| Field | Value |
|---|---|
| Review ID / location | LS-01 · `logsentinel.py` L318, 341, 366, 1449, 1514, 1670, 1941, 2014, 2021 |
| Category | A09 Security Logging and Monitoring Failures · CWE-390 |
| Severity | Low: hidden collection errors become blind spots |
| Status | Open |

**Remediation.** Catch specific exceptions, report them with `ctx.issue()`.

#### SIR-012: Usernames and host names not redacted before the AI call

| Field | Value |
|---|---|
| Review ID / location | LS-06 · [`Redactor` L1557-1590](../tools/logsentinel/logsentinel.py#L1557-L1590) |
| Category | A04 Insecure Design (privacy) · CWE-359 |
| Severity | Low |
| Status | Open, documented (use lab data or `--offline`) |

**Remediation.** Optional `--redact-users`.

#### SIR-013: PowerShell launched with `-ExecutionPolicy Bypass`

| Field | Value |
|---|---|
| Review ID / location | LS-04 · [`logsentinel.py` L921-922](../tools/logsentinel/logsentinel.py#L921-L922), [L977-978](../tools/logsentinel/logsentinel.py#L977-L978) |
| Category | A05 · (no CWE assigned: accepted pattern) |
| Severity | Info |
| Status | Accepted risk: arguments are internal constants and `int(hours)`, argument list, no shell |

#### SIR-014: Practice login script does not run

| Field | Value |
|---|---|
| Review ID / location | PY-02 · `python_1/home_destiny_guru.py` L6 (and `Correct_username` L4 vs `correct_username` L12) |
| Category | Code quality |
| Severity | Info |
| Status | Open. Evidence: `python -m py_compile` → `SyntaxError` at line 6 (2026-12-02, Rubric 3) |

### Test case summary

| Suite | Cases | Types | Executed | Result | Evidence |
|---|---|---|---|---|---|
| `secure_auth.py` unit tests | 22 (P01-P05, N01-N08, E01-E09) | 5 positive, 8 negative, 9 edge | 2026-12-02, `python -B -m unittest -v`, Python 3.15.1, Windows 11 | **22/22 passed**, 4.536 s | [`code/test_run_2026-12-02.log`](code/test_run_2026-12-02.log), catalogue in [Rubric 3](Rubric_3_Code_Analysis_and_Testing.md#1a-secure_authpy-test-case-catalogue) |
| LogSentinel functional/security tests | LS-T1 SQLi detection, LS-T2 invalid API key, LS-T3 `%20`-encoded SQLi | positive, negative, edge | 2026-11-05, synthetic data from `make_samples.py` | 175 events → 22 findings. LS-T3 initially failed, fixed (bug #2). 6 bugs fixed in total | [`TEST-RESULTS.md`](../tools/logsentinel/TEST-RESULTS.md) |
| Static checks | compile checks, dangerous-API grep, `except` count | — | 2026-12-02 | `logsentinel.py` compiles. `home_destiny_guru.py` SyntaxError L6. 0 eval/exec/pickle/`shell=True` | [Rubric 3 §3](Rubric_3_Code_Analysis_and_Testing.md#3-static-checks-that-were-actually-run-2026-12-02) |
| SAST (Bandit / Semgrep / SonarLint) | — | — | ⬜ not run (Bandit not installed) | — | Rubric 3 "To complete" |
| DVWA dynamic tests | VA-01, VA-02, VA-03 (optional) | negative (attack) + secure comparison | ⬜ | — | [Rubric 4](Rubric_4_Vulnerability_Assessment.md#to-complete-in-the-lab) |

Traceability (test → control → issue): N07/E09 → SC-08 lockout → closes the brute-force part of SIR-001. P03/P04 → SC-07 → closes the plaintext part of SIR-001. LS-T3 → SC-02 → bug #2 fixed. LS-T2 → SC-09 fail-safe.

### Pending DVWA items

| Item | Report it feeds | Status |
|---|---|---|
| VA-01 SQL Injection (Low, then Impossible) | Rubric 4 Part B + new SIR-015 | ⬜ |
| VA-02 Reflected XSS (Low, then Impossible) | Rubric 4 Part B + new SIR-016 | ⬜ |
| VA-03 Brute Force (optional) | Rubric 4 Part B + new SIR-017 | ⬜ |
| LogSentinel detection of the DVWA traffic | Rubric 4 "Det" row | ⬜ |

## To complete in the lab

1. Run the DVWA tests in [Rubric 4](Rubric_4_Vulnerability_Assessment.md#to-complete-in-the-lab) and save the screenshots in [`screenshots/`](screenshots/README.md).
2. Copy the [vulnerability report template](templates/Vulnerability_Report_Template.md) to `DVWA_Vulnerability_Report.md` and fill it with the real results only.
3. Add SIR-015 … SIR-017 using the [issue report template](templates/Security_Issue_Report_Template.md), and fill the "Verification of fix" lines of SIR-005 and SIR-006 with the actual `git check-ignore` output.
4. Update the issue register counts and the README scorecard.

- [ ] Screenshot: `R6_dvwa_report_filled.png` (optional, the filled report open in VS Code preview)

## Sources

- [Rubric 3](Rubric_3_Code_Analysis_and_Testing.md), [Rubric 4](Rubric_4_Vulnerability_Assessment.md), [Rubric 5](Rubric_5_Security_Best_Practices.md)
- [`code/test_run_2026-12-02.log`](code/test_run_2026-12-02.log), [`../tools/logsentinel/TEST-RESULTS.md`](../tools/logsentinel/TEST-RESULTS.md)
- OWASP Top 10 2021. MITRE CWE. OWASP Web Security Testing Guide (reporting chapter). NIST SP 800-115 (reporting).
