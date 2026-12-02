# Secure Software Development 1

**Student:** Mostafa Hirch · DAE 6-month Cybersecurity Cohort · Semester 6 (11/09/26 – 12/03/26)
**Course weight:** 6 points (6 rubric criteria)
**Last updated:** 2026-12-02

This course folder documents secure-development work on code I actually own in this repo:

- **LogSentinel** ([`../tools/logsentinel/logsentinel.py`](../tools/logsentinel/logsentinel.py), 2,027 lines): my Python log-triage agent. Most of the real secure-coding evidence comes from it.
- **My portfolio contact page** (`website.html`): it had form validation and security headers. The file was deleted from the working tree on 2026-11-18 but can still be recovered from git commit `2605518`.
- **`code/secure_auth.py`**: an authentication module I wrote for this course. It has a password policy, scrypt hashing and lockout, plus a unittest suite that I **ran on 2026-12-02** (22/22 passed, log in [`code/test_run_2026-12-02.log`](code/test_run_2026-12-02.log)).

Status legend: ✅ Evidenced (linked) · 🟡 Partial · ⬜ To complete in lab

## Rubric scorecard

| # | Criterion | Status | Document | Key evidence |
|---|-----------|--------|----------|--------------|
| 1 | Set Up a Secure Development Environment | 🟡 | [Rubric_1_Secure_Dev_Environment.md](Rubric_1_Secure_Dev_Environment.md) | Root [`.gitignore`](../.gitignore) excludes `.env`, keys, reports and forensic images ✅. Security meta headers in `website.html` 🟡. SonarLint/GitGuardian install ⬜ |
| 2 | Implement Secure Coding Practices | ✅ | [Rubric_2_Secure_Coding_Practices.md](Rubric_2_Secure_Coding_Practices.md) | Validation of typed CLI args, IPs and timestamps, plus HTML form validation. Output encoding with `esc()` (L1745). Error handling in `ask_ai()`. Password-policy auth in [`code/secure_auth.py`](code/secure_auth.py) |
| 3 | Perform Code Analysis and Security Testing | 🟡 | [Rubric_3_Code_Analysis_and_Testing.md](Rubric_3_Code_Analysis_and_Testing.md) | 22 unit tests (positive/negative/edge) executed with a real log ✅. Manual ASVS-lite review with 14 findings ✅. LogSentinel TEST-RESULTS (6 bugs fixed) ✅. SAST tool run ⬜ |
| 4 | Conduct a Basic Vulnerability Assessment | 🟡 | [Rubric_4_Vulnerability_Assessment.md](Rubric_4_Vulnerability_Assessment.md) | Real code-level OWASP findings (A02, A04, A05, A07) 🟡. DVWA SQLi and XSS test plan fully written, execution ⬜ |
| 5 | Apply Security Best Practices in Development | ✅ | [Rubric_5_Security_Best_Practices.md](Rubric_5_Security_Best_Practices.md) | Coding standard applied, measure → purpose table for every control |
| 6 | Produce Security Documentation and Reporting | 🟡 | [Rubric_6_Security_Documentation.md](Rubric_6_Security_Documentation.md) | Report index, filled issue reports, [templates](templates/). DVWA results pending |

## Folder contents

```
secure_software_development_1/
  README.md                                  this scorecard
  Rubric_1_Secure_Dev_Environment.md ... Rubric_6_Security_Documentation.md
  code/secure_auth.py                        auth module (stdlib only)
  code/test_secure_auth.py                   22 unittest cases
  code/test_run_2026-12-02.log               real execution log
  templates/Security_Issue_Report_Template.md
  templates/Security_Test_Case_Template.md
  templates/Vulnerability_Report_Template.md
  screenshots/                               R<n>_<desc>.png
```

## Remaining lab work

- [ ] R1: Install **SonarQube for IDE** (formerly SonarLint) and **GitGuardian** in VS Code. Screenshot both in the Extensions view (`R1_vscode_extensions.png`).
- [ ] R1: Run `ggshield secret scan repo .` (or `ggshield secret scan path -r .`) and screenshot the result (`R1_ggshield_scan.png`).
- [ ] R1: Screenshot `git check-ignore -v tools/logsentinel/.env` showing the `.gitignore` rule that matches (`R1_gitignore_check.png`).
- [ ] R1: Optional Flask + flask-talisman demo with screenshots of the response headers. Commands are in Rubric 1.
- [ ] R3: Run `bandit -r tools/logsentinel secure_software_development_1/code` (in a venv) and SonarLint on `logsentinel.py`. Paste the findings into the Rubric 3 table and screenshot them.
- [ ] R4: On DVWA (`http://192.168.78.5/DVWA/`, security = Low), execute VA-01 SQLi and VA-02 reflected XSS (plus optional VA-03 brute force). Fill in the result cells and save screenshots.
- [ ] R6: Copy the DVWA results into the vulnerability report and update the issue statuses.
