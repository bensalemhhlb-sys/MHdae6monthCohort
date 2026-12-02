# Security Test Case Template

One row or block per test case. Types: **Positive** (valid use works securely), **Negative** (invalid or malicious input is rejected safely), **Edge** (boundaries, unusual encodings, extreme sizes). Executed examples: [Rubric 3](../Rubric_3_Code_Analysis_and_Testing.md#1-security-test-cases), summary in [Rubric 6](../Rubric_6_Security_Documentation.md#test-case-summary).

```markdown
### TC-<ID>: <short title>

| Field | Value |
|---|---|
| Test ID / type | <P01 / N01 / E01 / VA-01> · Positive / Negative / Edge |
| Requirement / control tested | <e.g. SC-08 lockout, ASVS V2.2.1, OWASP A07> |
| Component | <file / module / URL> |
| Preconditions | <environment, accounts, security level, test data> |
| Test data / input | <describe the input; do not paste live secrets> |
| Steps | 1. … 2. … 3. … |
| Expected result (secure behaviour) | <what must happen> |
| Actual result | <filled only after execution> |
| Pass / Fail | <after execution> |
| Evidence | <log file, screenshot name, command output link> |
| Executed by / date | <name> / YYYY-MM-DD |
| Linked issue | <SIR-NNN if the test failed> |
```

## Summary table format

| ID | Type | Control | Input | Expected | Actual | Result | Evidence |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

Rule: "Actual" and "Result" stay empty until the test has really been executed. Planned tests are marked ⬜.
