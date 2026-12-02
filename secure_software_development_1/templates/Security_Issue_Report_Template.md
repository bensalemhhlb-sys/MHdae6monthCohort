# Security Issue Report (SIR) Template

Use one block per issue. Number issues `SIR-001`, `SIR-002`, … and never reuse a number. Filled examples: [Rubric 6](../Rubric_6_Security_Documentation.md#filled-security-issue-reports).

```markdown
### SIR-NNN: <short title>

| Field | Value |
|---|---|
| Report ID | SIR-NNN (review ID: <e.g. LS-03>) |
| Date found / reported by | YYYY-MM-DD / <name> |
| Component / version | <file, module, commit> |
| Location | <file:line(s)> |
| Category | OWASP Top 10 2021 <Axx Name> · CWE-<n> |
| Severity | Critical / High / Medium / Low / Info (+ one-line justification: likelihood × impact) |
| How found | Code review / SAST tool <name> / unit test <ID> / dynamic test <ID> |
| Status | Open / In progress / Mitigated / Fixed / Accepted risk / Closed |
| Owner / target date | <name> / YYYY-MM-DD |

**Description.** What is wrong, in 2-4 sentences.

**Steps to reproduce / verify.** Numbered steps or commands. Do not include live secrets or real personal data.

**Impact.** What an attacker could do, and who is affected.

**Remediation.** The fix (primary) and defence-in-depth measures.

**Verification of fix.** Test ID or command that proves the fix, with date and result. Leave empty until it has actually been run.

**Evidence.** Links to logs, screenshots (`screenshots/R<n>_<desc>.png`), commits.
```

## Severity guide

| Severity | Use when |
|---|---|
| Critical | Remote, unauthenticated compromise or exposure of secrets/data, easy to exploit |
| High | Compromise or credential exposure with some precondition |
| Medium | Weakens a security control, or exploitable only with user interaction / local access |
| Low | Defence-in-depth gap, no direct exploit path known |
| Info | Code quality or a risky pattern that is not currently exploitable |
