# Rubric 6: Exported Interaction Documentation

## Rubric requirement (verbatim)

> Exported Interaction Documentation: an export that includes all AI interactions and outputs.

## Status summary

| Sub-requirement | Status | Where |
|---|---|---|
| Export of the chat interactions (R4 iterations, R5 generations) | ⬜ | [`exports/`](exports/) (empty until I export) |
| Export of the LogSentinel AI interaction (prompt + reply) | 🟡 | The prompt is in the source code. The replies are in my HTML reports, which are not in the repo (host data). |
| Generated outputs saved | ⬜ | [`outputs/`](outputs/) |
| Index linking every interaction to its export file | ⬜ | Session log in [exports/README.md](exports/README.md#session-log) |
| Instructions for exporting and counting tokens | ✅ | [exports/README.md](exports/README.md) |

## Evidence from my lab

- The full prompt sent by my tool is in version control: `SYSTEM_PROMPT` in [`logsentinel.py`](../tools/logsentinel/logsentinel.py) L1621-1634, with the request at L1646-1649.
- The AI replies are stored inside each LogSentinel HTML report (AI summary, "AI - verify" findings, narrative). The report history (6 reports, 2026-11-06 to 2026-11-23) is listed in my [AI-integration doc](../learning/_Documentation%20of%20AI%20Integration%20in%20the%20Home%20Lab.pdf). I did not put the host reports in the repo on purpose because they contain host data.
- The synthetic-data report (`samples/report_ai.html`) contains no personal data, so it is safe to export.

## Deliverable: export plan

| Interaction | Tool | Export method | File in `exports/` |
|---|---|---|---|
| R4 P1-P3 (v1-v3) | ChatGPT or Claude | Account data export, or print each chat to PDF | `R4_P1.pdf`, `R4_P2.pdf`, `R4_P3.pdf` |
| R5 T1, T2 | ChatGPT or Claude | Print chat to PDF | `R5_text.pdf` |
| R5 I1, I2 | Image tool | Print chat to PDF + save images to `outputs/` | `R5_images.pdf` |
| LogSentinel AI run (synthetic samples) | LogSentinel / OpenRouter | Copy `samples/report_ai.html`, or print it to PDF | `R6_logsentinel_sample_report_ai.pdf` |
| LogSentinel AI run (2026-11-23, host) | LogSentinel / OpenRouter | Print only the AI section to PDF, **masking the host name and any personal data** | `R6_logsentinel_2026-11-23_ai_section.pdf` (optional) |
| OpenRouter token usage | OpenRouter Activity page | Screenshot | `../screenshots/R1_openrouter_token_usage.png` |

Full instructions and the session log table are in [exports/README.md](exports/README.md).

## To complete in the lab

- [ ] Do the R4 and R5 runs, then export them (see [exports/README.md](exports/README.md)).
- [ ] Before committing, check each export for personal data (e-mail, name, API keys). Never export or commit the `.env` file.
- [ ] Fill in the session log so that every AI interaction in this folder points to an export file.
- [ ] Screenshot the exports folder listing: `screenshots/R6_exports_folder.png`.

## Sources

- [`tools/logsentinel/logsentinel.py`](../tools/logsentinel/logsentinel.py)
- [`learning/_Documentation of AI Integration in the Home Lab.pdf`](../learning/_Documentation%20of%20AI%20Integration%20in%20the%20Home%20Lab.pdf)
- [exports/README.md](exports/README.md)
