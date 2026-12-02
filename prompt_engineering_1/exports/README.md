# Exports: AI interaction records

Put the exported AI conversations here (PDF, HTML, JSON or Markdown). This folder is the evidence for [Rubric 6](../Rubric_6_Exported_Interaction_Documentation.md). The token counts also support [Rubric 1](../Rubric_1_Tokenization_and_Data_Utilization.md).

> Before committing: open each export and remove or mask personal data (e-mail address, full name, API keys, host names). Never put a `.env` file or a live API key in here.

## How to export

### ChatGPT
1. **Settings → Data controls → Export data → Confirm export.**
2. You will get an e-mail with a download link to a `.zip` file. It contains `chat.html` (all conversations, readable in a browser) and `conversations.json`.
3. Keep only the conversations for this course. Save them here as e.g. `R4_P1_chatgpt.html`, or print the relevant chat to PDF (see below).
4. Generated images are in the same zip file. Copy them to [`../outputs/`](../outputs/).

### Claude (claude.ai)
1. **Settings → Privacy → Export data.**
2. You will get an e-mail with a download link to a `.zip` file containing `conversations.json`.
3. Keep only the relevant conversations, or use the print-to-PDF method for single chats.

### Any tool: print one conversation to PDF
1. Open the conversation and scroll to the top so that the whole chat loads.
2. Press `Ctrl+P` → Destination **Save as PDF** → enable "Background graphics" → Save.
3. Name it `R<rubric>_<prompt>_<tool>.pdf`, e.g. `R4_P2_claude.pdf`.

### LogSentinel AI output
- Synthetic data (safe to share): `python make_samples.py`, then `python logsentinel.py --logs samples --out samples/report_ai.html`. Copy `report_ai.html` here, or print it to PDF.
- Host reports: print only the AI summary / "AI - verify" findings, and mask the host name and personal data first.

## How to count tokens

| Method | How |
|---|---|
| OpenAI tokenizer page | Open the OpenAI "Tokenizer" page on platform.openai.com, paste the prompt or response, and read the token count. Take a screenshot. |
| `tiktoken` (Python) | `pip install tiktoken`, then run the snippet below |
| OpenRouter (for LogSentinel runs) | Dashboard → **Activity**. Each request shows its input (prompt) and output (completion) token counts. |
| Rule of thumb | About **4 characters per token** for English text (about 0.75 words per token). Logs with IPs, hashes and timestamps use more tokens per character. Always label this as an *estimate*. |

```python
# count_tokens.py - usage: python count_tokens.py file.txt
import sys, tiktoken
enc = tiktoken.get_encoding("cl100k_base")   # GPT-4-era encoding; other models differ slightly
text = open(sys.argv[1], encoding="utf-8").read()
print(len(text), "characters ->", len(enc.encode(text)), "tokens")
```

Different models use different tokenizers (e.g. Nemotron or Claude). A tiktoken count is a close approximation, not the exact billed number. The OpenRouter Activity page shows the provider's actual count.

## Session log

One row per AI interaction. Every interaction in this course folder must appear here with an export file.

| # | Date | Tool / model | Rubric / prompt ID | Guided? | Input tokens | Output tokens | Count method (measured / estimate) | Export file | Output file |
|---|---|---|---|---|---|---|---|---|---|
| 1 | | | R4 P1 v1 | Unguided | | | | | |
| 2 | | | R4 P1 v2 | Guided | | | | | |
| 3 | | | R4 P1 v3 | Guided (refined) | | | | | |
| 4 | | | R4 P2 v1 | Unguided | | | | | `outputs/R4_P2_v1.py` |
| 5 | | | R4 P2 v2 | Guided | | | | | `outputs/R4_P2_v2.py` |
| 6 | | | R4 P2 v3 | Guided (refined) | | | | | `outputs/R4_P2_v3.py` |
| 7 | | | R4 P3 v1 | Unguided | | | | | |
| 8 | | | R4 P3 v2 | Guided | | | | | |
| 9 | | | R4 P3 v3 | Guided (refined) | | | | | |
| 10 | | | R5 T1 | Guided | | | | | `outputs/R5_T1_logsentinel_case_study.md` |
| 11 | | | R5 T2 | Guided | | | | | `outputs/R5_T2_cleartext_awareness.md` |
| 12 | | | R5 I1 | Guided | | | | | `outputs/R5_I1_opnsense_lan_dmz.png` |
| 13 | | | R5 I2 | Guided | | | | | `outputs/R5_I2_awareness_poster.png` |
| 14 | | LogSentinel → OpenRouter | R1/R3 AI run | Guided (`SYSTEM_PROMPT`) | | | | | |
| | | | | | | | **Total** | | |
