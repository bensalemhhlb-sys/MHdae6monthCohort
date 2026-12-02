# Rubric 3: Perform Code Analysis and Security Testing

## Rubric requirement (verbatim)

> Perform Code Analysis and Security Testing: static analysis security tool with documented findings; code review with a security checklist; at least 3 security test cases (positive, negative, edge); test results incl. issues, tool evidence, execution logs.

## Status summary

| Sub-requirement | Status | Evidence |
|---|---|---|
| Static analysis **security tool** with documented findings | ⬜ / 🟡 | Python compile check ran (no syntax errors in `logsentinel.py`). `bandit` is **not installed** on the host (`No module named bandit`, 2026-12-02), so the SAST run is still to do. A grep-based manual SAST of dangerous APIs is documented below |
| Code review with a security checklist | ✅ | ASVS-lite checklist applied to `logsentinel.py`, `website.html`, `home_destiny_guru.py`, `secure_auth.py`. 14 findings below |
| ≥ 3 security test cases (positive, negative, edge) | ✅ | 22 unit tests: 5 positive, 8 negative, 9 edge ([`code/test_secure_auth.py`](code/test_secure_auth.py)). Plus 3 LogSentinel tests from [`TEST-RESULTS.md`](../tools/logsentinel/TEST-RESULTS.md) |
| Test results incl. issues, tool evidence, execution logs | ✅ | [`code/test_run_2026-12-02.log`](code/test_run_2026-12-02.log) (real). LogSentinel test log with 6 bugs found and fixed |

## Evidence from my lab (real, linked)

### 1. Security test cases

#### 1a. `secure_auth.py`: test case catalogue

| ID | Type | Test | Input | Expected | Result |
|---|---|---|---|---|---|
| P01 | Positive | Valid login | `analyst01` / compliant password | `(True, "Login successful.")` | ✅ pass |
| P02 | Positive | Username canonicalisation | `"  Analyst01 "` | login succeeds | ✅ pass |
| P03 | Positive | Hash never contains plaintext | stored hash | starts `scrypt$`, no password substring | ✅ pass |
| P04 | Positive | Per-user random salt | same password hashed twice | two different hashes | ✅ pass |
| P05 | Positive | Success resets failure counter | 4 fails, success, 4 fails | not locked | ✅ pass |
| N01 | Negative | Wrong password | wrong password | generic `Invalid username or password.` | ✅ pass |
| N02 | Negative | User enumeration | unknown user vs wrong password | identical messages | ✅ pass |
| N03 | Negative | Weak passwords (6 sub-tests) | short / no upper / no lower / no digit / no symbol / `Password123!` | `PolicyError` naming the rule | ✅ pass |
| N04 | Negative | Password contains username | `mostafa` / `Mostafa-2026-Lab!` | rejected | ✅ pass |
| N05 | Negative | Invalid usernames (6 sub-tests) | `ab`, `1startsdigit`, `has space`, `semi;colon`, 33×`a`, `<script>` | rejected | ✅ pass |
| N06 | Negative | Duplicate registration | existing username | generic registration error | ✅ pass |
| N07 | Negative | Lockout | 5 wrong, then correct password | still refused, same generic message | ✅ pass |
| N08 | Negative | Tampered stored hash | `md5$abc`, garbage, `None` | `False`, no exception | ✅ pass |
| E01 | Edge | Empty input | `""` / `""` | rejected, generic | ✅ pass |
| E02 | Edge | Length boundaries | 11 / 12 / 128 / 129 chars | 12 and 128 accepted. 11 and 129 rejected | ✅ pass |
| E03 | Edge | **1000-character password** | `"Aa1!" * 250` | rejected "at most 128" at registration, login refused without hashing | ✅ pass |
| E04 | Edge | **Unicode password** + NFKC | `Pässwörd-Ünïcode-7`, then its NFD form | both log in | ✅ pass |
| E05 | Edge | Unicode / homoglyph usernames | `usér`, Cyrillic `аdmin`, `用户名` | rejected | ✅ pass |
| E06 | Edge | **SQL-like username** | `admin' OR '1'='1` | rejected at registration, generic at login | ✅ pass |
| E07 | Edge | SQL-like password is just data | `' OR '1'='1'; --Aa9` | stored and verified literally. `' OR 1=1 --` fails | ✅ pass |
| E08 | Edge | NUL byte / non-string types | `\x00`, `None`, integers | rejected, no crash | ✅ pass |
| E09 | Edge | Lockout expiry | fake clock +899 s / +901 s | locked / unlocked | ✅ pass |

#### 1b. LogSentinel: real tests from [`TEST-RESULTS.md`](../tools/logsentinel/TEST-RESULTS.md) (2026-11-05)

All data was **synthetic test data** produced by [`make_samples.py`](../tools/logsentinel/make_samples.py). It is not a real attack.

| ID | Type | Test | Expected | Actual (as recorded) |
|---|---|---|---|---|
| LS-T1 | Positive | Detect SQL injection in `access.log` (sqlmap, `id=1' OR 1=1--`) | "SQL injection attempts" finding | ✅ detected. Run produced 175 events → 22 findings (4 critical) |
| LS-T2 | Negative | Invalid OpenRouter API key | no crash, rule-only report | ✅ "clean rule-based report (HTTP 401 shown in output)" |
| LS-T3 | Edge | URL-encoded payload (`%20` instead of spaces) | still detected | ❌ initially **missed**. Bug #2 "SQL injection rule missed `%20`-encoded payloads" was fixed. The current regex at [L1206](../tools/logsentinel/logsentinel.py#L1206) contains `(\s|%20|\+)` and `(\'|%27)` |

Issues found by that test campaign (all fixed): `--logs` crash, `%20` SQLi bypass, wrong tool tagging that blocked correlation, documentation-range IPs labelled "internal host", unsuitable fallback models, and AI replies truncated at 2,500 tokens (raised to 8,000 with salvage).

### 2. Unit test execution (real, executed 2026-12-02)

Command run in `secure_software_development_1/code` on the Windows 11 host. The output is copied from [`code/test_run_2026-12-02.log`](code/test_run_2026-12-02.log):

```text
# Executed 2026-12-02 13:47:33 EST on Windows 11 host, Python 3.15.1
# Command: python -B -m unittest -v   (folder: secure_software_development_1/code)
test_E01_empty_inputs (test_secure_auth.EdgeCaseTests.test_E01_empty_inputs) ... ok
test_E02_length_boundaries_12_and_128 (test_secure_auth.EdgeCaseTests.test_E02_length_boundaries_12_and_128) ... ok
test_E03_1000_character_password_rejected_without_crash (test_secure_auth.EdgeCaseTests.test_E03_1000_character_password_rejected_without_crash) ... ok
test_E04_unicode_password_accepted_and_nfkc_normalised (test_secure_auth.EdgeCaseTests.test_E04_unicode_password_accepted_and_nfkc_normalised) ... ok
test_E05_unicode_and_homoglyph_usernames_rejected (test_secure_auth.EdgeCaseTests.test_E05_unicode_and_homoglyph_usernames_rejected) ... ok
test_E06_sql_like_username_rejected (test_secure_auth.EdgeCaseTests.test_E06_sql_like_username_rejected) ... ok
test_E07_sql_like_password_is_just_data (test_secure_auth.EdgeCaseTests.test_E07_sql_like_password_is_just_data) ... ok
test_E08_nul_byte_and_non_string_input (test_secure_auth.EdgeCaseTests.test_E08_nul_byte_and_non_string_input) ... ok
test_E09_lockout_expires_after_15_minutes (test_secure_auth.EdgeCaseTests.test_E09_lockout_expires_after_15_minutes) ... ok
test_N01_wrong_password_generic_message (test_secure_auth.NegativeTests.test_N01_wrong_password_generic_message) ... ok
test_N02_unknown_user_gets_identical_message (test_secure_auth.NegativeTests.test_N02_unknown_user_gets_identical_message) ... ok
test_N03_weak_passwords_rejected (test_secure_auth.NegativeTests.test_N03_weak_passwords_rejected) ... ok
test_N04_password_containing_username_rejected (test_secure_auth.NegativeTests.test_N04_password_containing_username_rejected) ... ok
test_N05_invalid_usernames_rejected (test_secure_auth.NegativeTests.test_N05_invalid_usernames_rejected) ... ok
test_N06_duplicate_registration_rejected_generically (test_secure_auth.NegativeTests.test_N06_duplicate_registration_rejected_generically) ... ok
test_N07_lockout_after_five_failures_blocks_correct_password (test_secure_auth.NegativeTests.test_N07_lockout_after_five_failures_blocks_correct_password) ... ok
test_N08_tampered_hash_fails_closed (test_secure_auth.NegativeTests.test_N08_tampered_hash_fails_closed) ... ok
test_P01_valid_login_succeeds (test_secure_auth.PositiveTests.test_P01_valid_login_succeeds) ... ok
test_P02_username_is_case_insensitive_and_trimmed (test_secure_auth.PositiveTests.test_P02_username_is_case_insensitive_and_trimmed) ... ok
test_P03_hash_does_not_contain_plaintext (test_secure_auth.PositiveTests.test_P03_hash_does_not_contain_plaintext) ... ok
test_P04_same_password_gets_different_salt_and_hash (test_secure_auth.PositiveTests.test_P04_same_password_gets_different_salt_and_hash) ... ok
test_P05_successful_login_resets_failure_counter (test_secure_auth.PositiveTests.test_P05_successful_login_resets_failure_counter) ... ok

----------------------------------------------------------------------
Ran 22 tests in 4.536s

OK
# exit code: 0
```

Result: **22/22 passed, 0 failures, 0 errors** (about 4.5-5 s, dominated by the scrypt work factor, which is intended).

### 3. Static checks that were actually run (2026-12-02)

| Check | Command | Result |
|---|---|---|
| Syntax / compile check of LogSentinel | `python -m py_compile tools/logsentinel/logsentinel.py` (then repeated with `compile()` and no bytecode written) | OK, no syntax errors, 2,027 lines |
| Syntax check of old login script | `python -m py_compile python_1/home_destiny_guru.py` | `SyntaxError: invalid syntax` at line 6 (`computer weather = 76`) |
| Bandit available? | `python -m bandit --version` | `No module named bandit`. Not installed, run pending (see below) |
| Dangerous-API grep (manual SAST) | search `logsentinel.py` for `eval(`, `exec(`, `pickle`, `yaml`, `shell=True`, `subprocess` | **0** eval/exec/pickle/yaml/`shell=True`. `subprocess.run` used with **argument lists** at L380, L921, L977 |
| Broad exception handlers | count `except Exception` | **18** occurrences, **9** of which are `except Exception:` + `pass` (L318, 341, 366, 1449, 1514, 1670, 1941, 2014, 2021) |

## Deliverable: security code review

### Checklist used (OWASP ASVS 4.0-lite, adapted for a CLI tool + static page)

| # | Check (ASVS area) | logsentinel.py | website.html | home_destiny_guru.py | secure_auth.py |
|---|---|---|---|---|---|
| C1 | No hard-coded secrets (V2.10, V6.4) | ✅ key from arg/env/.env | ✅ | ❌ PY-01 | ✅ |
| C2 | Secrets excluded from VCS (V14.3) | ✅ now (was ❌, LS-03) | n/a | ❌ in source | ✅ |
| C3 | Input validated by allow-list / type (V5.1) | ✅ argparse, ipaddress, caps | 🟡 client-side only (WEB-05) | ❌ `int(input())` uncaught | ✅ regex allow-list |
| C4 | Output encoded for context (V5.3) | ✅ `esc()` everywhere | 🟡 WEB-01, WEB-02 | n/a | n/a |
| C5 | No dangerous deserialisation / eval (V5.5) | ✅ | ✅ | ✅ | ✅ |
| C6 | OS command calls without shell (V5.3.8) | ✅ arg lists. 🟡 LS-04 | n/a | n/a | n/a |
| C7 | Errors do not leak secrets / stack traces (V7.4) | ✅ trimmed to 200 chars | ✅ | n/a | ✅ generic |
| C8 | Errors not silently swallowed (V7.4) | 🟡 LS-01 | ✅ | n/a | ✅ |
| C9 | Passwords hashed with salted adaptive KDF (V2.4) | n/a | n/a | ❌ plaintext compare | ✅ scrypt |
| C10 | Brute-force protection (V2.2.1) | n/a | 🟡 client rate limit | ❌ unlimited loop | ✅ lockout |
| C11 | Security headers / CSP (V14.4) | 🟡 LS-05 | 🟡 WEB-03, WEB-04 | n/a | n/a |
| C12 | Sensitive data minimised before sending to third parties (V8.3) | ✅ Redactor. 🟡 LS-06 | n/a | n/a | ✅ no password logging |
| C13 | Resource limits / DoS (V12.1) | ✅ read_tail, digest budget | ✅ maxlength | n/a | ✅ 128-char cap |

### Findings

| ID | File:line | Finding | Severity | OWASP 2021 | Status / fix |
|---|---|---|---|---|---|
| LS-01 | `logsentinel.py` L318, 341, 366, 1449, 1514, 1670, 1941, 2014, 2021 | `except Exception: pass` hides errors (e.g. a malformed `.env` at L1514 is silently ignored) | Low | A09 Logging & Monitoring Failures | Open. Narrow to specific exceptions, log to `ctx.issue()` |
| LS-02 | L1934, L1501-1502 | `--api-key` on the command line ends up in shell history and the process list | Medium | A07 / A02 | Mitigated: help text says "prefer OPENROUTER_API_KEY env var or .env file". Recommend removing the flag or warning when it is used |
| LS-03 | `tools/logsentinel/.env` | `.env` with a live key lived beside a tracked tool with no ignore rule | Medium | A05 Security Misconfiguration | **Fixed**: root [`.gitignore`](../.gitignore) `.env`, `*.env`. Also run `ggshield secret scan repo .` (R1) to confirm history is clean |
| LS-04 | L921-922, L977-978 | PowerShell started with `-ExecutionPolicy Bypass` | Low / Info | A05 | Accepted. The command is built from internal constants and `int(hours)`, no user strings, no shell |
| LS-05 | `render()` L1794-1891 | HTML report has an inline `<script>` (L1884) and no Content-Security-Policy | Low | A05 / A03 | Open. Defence-in-depth: add `<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; script-src 'sha256-…'">` |
| LS-06 | `Redactor` L1557-1590 | Usernames and hostnames are not masked before the AI call | Low (privacy) | A04 Insecure Design | Documented in the README ("use lab data only"). Option: add `--redact-users` |
| LS-07 | `reports/` | Reports contain real host logs | Medium (privacy) | A01 / data exposure | **Fixed**: `tools/logsentinel/reports/` in `.gitignore` |
| WEB-01 | `website.html` L520-527 | `sanitize()` encodes via `textContent → innerHTML`, then **reverses `&amp;` back to `&`**, so its output is not safe to insert as HTML. Length checks are also run on the encoded string | Low | A03 Injection (XSS) | Open. Validate the raw value. Encode only at output time with `textContent` |
| WEB-02 | L641 | `span.innerHTML = lines[lineIdx]`. Today the array is hard-coded (not user input), so it is not exploitable, but it is a risky sink | Info | A03 | Open. Use `textContent` + CSS classes |
| WEB-03 | L9-10 | CSP `script-src 'unsafe-inline'` allows inline scripts, which removes most of CSP's XSS protection | Medium | A05 | Open. Move JS to `main.js`, use `script-src 'self'` |
| WEB-04 | L9-14 | `frame-ancestors`, `X-Frame-Options`, `nosniff`, `Permissions-Policy` set via `<meta>` are **ignored by browsers** (they must be HTTP headers). Clickjacking protection is not actually active | Medium | A05 | Open. Serve with real headers (Flask/Talisman, Netlify `_headers`, Cloudflare) or add a frame-busting fallback |
| WEB-05 | L511-540, L700-731 | Token, honeypot and rate limit are all client-side (`sessionStorage`). Any script or curl bypasses them, and there is no backend | Medium | A04 Insecure Design | Open. Must be re-implemented server-side when a backend exists |
| PY-01 | `python_1/home_destiny_guru.py` L4-5, L12 | **Hard-coded username and password** in source, plaintext comparison, unlimited retries | High (if deployed) | A07 Identification & Authentication Failures | Superseded by `code/secure_auth.py`. Remove the literal from the file and from history if the value is reused anywhere |
| PY-02 | same file, L6 | `SyntaxError` (`computer weather = 76`). Also `Correct_username` (L4) vs `correct_username` (L12) gives a NameError | Info (quality) | — | Open, practice script |

The password value itself is intentionally **not reproduced** in this report.

## To complete in the lab

```powershell
# Windows host, repo root, inside a virtual environment (do not install globally)
python -m venv .venv-sec ; .\.venv-sec\Scripts\activate
pip install bandit semgrep
bandit -r tools\logsentinel secure_software_development_1\code -f txt -o secure_software_development_1\code\bandit_report.txt
bandit -r tools\logsentinel -ll        # medium+ only, for the screenshot
semgrep --config p/python --config p/secrets tools\logsentinel secure_software_development_1\code
# VS Code: open logsentinel.py with SonarQube for IDE enabled -> Problems panel
```

Expected Bandit hits to confirm or dismiss: B404/B603 (`subprocess` usage, L380/921/977), B110 (`try/except/pass`, matches LS-01), B310 (`urllib.request.urlopen`, L1526). Triage each as true positive / accepted risk / false positive.

| Tool | Finding ID | File:line | Severity | Triage | Screenshot |
|---|---|---|---|---|---|
| Bandit | | | | | [ ] `R3_bandit_output.png` |
| Bandit | | | | | |
| Semgrep | | | | | [ ] `R3_semgrep_output.png` |
| SonarLint | | | | | [ ] `R3_sonarlint_problems.png` |

- [ ] Screenshot of the `python -m unittest -v` run in the VS Code terminal (`R3_unittest_pass.png`). Re-run it, as the log above already exists.

## Sources

- [`code/test_secure_auth.py`](code/test_secure_auth.py), [`code/test_run_2026-12-02.log`](code/test_run_2026-12-02.log)
- [`../tools/logsentinel/TEST-RESULTS.md`](../tools/logsentinel/TEST-RESULTS.md), [`../tools/logsentinel/logsentinel.py`](../tools/logsentinel/logsentinel.py)
- [`../python_1/home_destiny_guru.py`](../python_1/home_destiny_guru.py), `website.html` (commit `2605518`)
- OWASP ASVS 4.0.3. OWASP Top 10 2021. Bandit documentation (test IDs B110, B310, B404, B603).
