# Prompt Engineering 1

**Student:** Mostafa Hirch, DAE 6-month cybersecurity cohort
**Semester 6:** 11/09/26 - 12/03/26
**Main evidence:** my LogSentinel log-triage tool, which sends a structured prompt to an LLM via OpenRouter ([`tools/logsentinel/`](../tools/logsentinel/)), and my AI-integration write-up ([`learning/_Documentation of AI Integration in the Home Lab.pdf`](../learning/_Documentation%20of%20AI%20Integration%20in%20the%20Home%20Lab.pdf), 2026-11-23).

Status key: ✅ Evidenced (linked to a source) · 🟡 Partial (real evidence exists, something still needs adding) · ⬜ To complete (prompts are drafted, I still need to run them)

## Rubric scorecard

| # | Criterion | Status | Document | Key evidence |
|---|-----------|--------|----------|--------------|
| R1 | Tokenization and Data Utilization (interactions of at least 3,000 tokens) | 🟡 | [Rubric_1_Tokenization_and_Data_Utilization.md](Rubric_1_Tokenization_and_Data_Utilization.md) | LogSentinel sends a digest of up to 14,000 characters (about 3,500 tokens, *estimate*) plus a system prompt of 1,177 characters (about 300 tokens), with `max_tokens` 8000. The real bug "AI replies were cut at 2,500 tokens" was fixed. Still needed: a measured token count (OpenRouter Activity screenshot or tokenizer). |
| R2 | AI Hallucination Management | 🟡 | [Rubric_2_AI_Hallucination_Management.md](Rubric_2_AI_Hallucination_Management.md) | Week 10 Day 4 shows VLANs 10.10.10-40.x that do not exist in my lab. Week 12 Day 2-4 claim a vsftpd 2.3.4 root shell, but Week 7 shows that exploit failed. Both have a correction table. LogSentinel has design controls against hallucination ("Do not invent events", "AI - verify"). Still needed: confirm which AI chat produced the pages. |
| R3 | Multimodal AI Task Execution (2 or more domains) | 🟡 | [Rubric_3_Multimodal_AI_Task_Execution.md](Rubric_3_Multimodal_AI_Task_Execution.md) | Data analysis: AI log triage on real runs (2026-11-09, 11-14, 11-23). Text composition: AI executive summaries and attack narrative. Code generation: Claude-made SVG diagrams. Still needed: screenshots of the AI sections in the reports. |
| R4 | Prompt Design and Iteration (3 or more prompts, guided and unguided) | 🟡 | [Rubric_4_Prompt_Design_and_Iteration.md](Rubric_4_Prompt_Design_and_Iteration.md) | The real `SYSTEM_PROMPT` (guided: role, constraints, JSON schema) and its real iteration (length limits added after the 2,500-token truncation bug). The 3-prompt v1/v2/v3 log is drafted but not run yet. |
| R5 | Text and Image Generation Workflow (2 text + 2 image) | 🟡 / ⬜ | [Rubric_5_Text_and_Image_Generation_Workflow.md](Rubric_5_Text_and_Image_Generation_Workflow.md) | Text 🟡: real AI-generated report summaries (cited). Images ⬜: 2 image prompts drafted (OPNsense LAN/DMZ diagram, security-awareness poster). The SVG diagrams are *code* output, not image-model output. |
| R6 | Exported Interaction Documentation | ⬜ | [Rubric_6_Exported_Interaction_Documentation.md](Rubric_6_Exported_Interaction_Documentation.md) · [exports/README.md](exports/README.md) | How to export, how to count tokens, and a session log table to fill in. No export is saved yet. |

## Remaining work checklist

- [ ] **R1:** In the OpenRouter dashboard (Activity), screenshot the token counts for one LogSentinel AI run. Save it as `screenshots/R1_openrouter_token_usage.png`. Alternatively, measure a saved digest with the tokenizer (see [exports/README.md](exports/README.md)).
- [ ] **R1/R4:** Run the 3 prompt iterations (9 chats in total). Record the token counts in the session log.
- [ ] **R2:** Note which AI chat or tool produced Week 10 Day 4 and Week 12 Day 2-4. Screenshot the original chat if I still have it. Correct those lab docs (or add an erratum note to them).
- [ ] **R3:** Screenshot the "AI - verify" finding and the AI summary from the 2026-11-23 report. Use `screenshots/R3_logsentinel_ai_summary.png`, and mask any personal data first.
- [ ] **R4:** Fill in the response and observation columns of the iteration log.
- [ ] **R5:** Run the 2 text and 2 image prompts and save the results in `outputs/`.
- [ ] **R6:** Export the chats (ChatGPT/Claude) and add the files to `exports/`. Fill in the session log table.

## Folder layout

```
prompt_engineering_1/
  README.md                 this scorecard
  Rubric_1_... - Rubric_6_  one document per criterion
  exports/README.md         export + token-counting instructions, session log
  outputs/                  generated text/images go here (R5)
  screenshots/              R<n>_<desc>.png
```

> **AI disclosure:** I drafted these documentation files with Claude (Claude Code) from the evidence in this repository. No AI response or result in this folder is invented. Empty cells mean I have not run that prompt yet.
