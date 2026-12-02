# Rubric 1: Tokenization and Data Utilization

## Rubric requirement (verbatim)

> Tokenization and Data Utilization: The documentation must include interactions containing at least 3,000 tokens to demonstrate understanding and effective use of tokenization concepts.

## Status summary

| Sub-requirement | Status | Where |
|---|---|---|
| A large-input AI interaction exists (real) | ✅ | LogSentinel AI runs on my Windows host: 2026-11-09 (489 events), 2026-11-14 (666 events), 2026-11-23 (564 events) |
| The interaction is designed around token budgets (input cap, output cap) | ✅ | [`logsentinel.py`](../tools/logsentinel/logsentinel.py): `--digest-chars` default 14000 (L1937), `max_tokens` 8000 (L1647) |
| A real tokenization problem was found and fixed | ✅ | [TEST-RESULTS.md](../tools/logsentinel/TEST-RESULTS.md), bug 6: replies cut at 2,500 tokens |
| Size of 3,000 tokens or more is shown | 🟡 | So far this is only an **estimate** from character counts (about 3,800 input tokens per call at the default budget). A measured count is still missing. |
| Export or screenshot showing token counts | ⬜ | See "To complete in the lab" |

## Evidence from my lab

### 1. What LogSentinel sends to the model

LogSentinel ([`logsentinel.py`](../tools/logsentinel/logsentinel.py)) never sends raw logs. `build_digest()` (L1593-1618) builds a compact digest with:

- a header line (host, OS, time window, number of events) and the detected tools;
- up to **30** rule-engine findings, each with a 200-character evidence sample;
- up to **60** *deduplicated* notable log lines, each cut to 220 characters, with a repeat counter `xN`;
- a hard cut at the character budget: `if len(text) > budget: text = text[:budget] + "\n...[truncated]"`.

The budget comes from the command line (L1937):

```python
ap.add_argument("--digest-chars", type=int, default=14000, help="max characters sent to the AI (default 14000)")
```

The request itself (L1646-1649):

```python
"model": m, "temperature": 0.2, "max_tokens": 8000,
"messages": [{"role": "system", "content": SYSTEM_PROMPT},
             {"role": "user", "content": "LOG DIGEST:\n\n" + digest}]
```

### 2. Token size estimate (labelled as an estimate)

I used the common rule of thumb of about 4 characters per token for English text:

| Part of the request | Characters | Estimated tokens |
|---|---|---|
| `SYSTEM_PROMPT` (L1621-1634), measured length | 1,177 | ~294 |
| User message: `"LOG DIGEST:\n\n"` + digest at the default budget | up to ~14,030 | up to ~3,508 |
| **Input per AI call (upper bound)** | ~15,200 | **~3,800** |
| Output allowed (`max_tokens`) | - | up to 8,000 |

Caveats I am aware of:
- Log text is full of IP addresses, timestamps, hex IDs and Windows event GUIDs. These usually split into **more** tokens per character than normal English, so 4 chars/token probably *underestimates* the real count.
- I do not know if each real run filled the full 14,000-character budget. With 489-666 events and up to 60 lines of about 220 characters plus 30 findings, it is likely close, but it is **not measured**. That is why this criterion is 🟡.

### 3. Real runs (large inputs)

Source: report history in my [AI-integration document](../learning/_Documentation%20of%20AI%20Integration%20in%20the%20Home%20Lab.pdf), host "Haitham", Windows 11, 24 h window, elevated. The reports themselves contain real host data and are intentionally not in the repo.

| Generated (UTC) | Analysis | Events | Crit | High | Med | Low | What the AI added |
|---|---|---|---|---|---|---|---|
| 2026-11-09 19:20 | AI (stealth/crouton-alpha fallback) | 489 | 0 | 3 | 9 | 8 | Secure Boot SBAT failure, VSS aborts |
| 2026-11-14 17:28 | AI (Nemotron 3 Ultra) | 666 | 0 | 3 | 9 | 8 | WMI 5858 burst, BitLocker key error, Npcap service failure |
| 2026-11-23 16:27 | AI (Nemotron 3 Ultra) | 564 | 0 | 1 | 6 | 11 | HIGH "Platform crypto/TPM subsystem degradation" (AI - verify); flagged PushNotification/LiveId/AppX warnings as normal noise |

(The 2026-11-06 AI run, 175 events, was the synthetic sample-data test from `make_samples.py`, not real host data.)

### 4. Real tokenization lesson: output truncation

From [TEST-RESULTS.md](../tools/logsentinel/TEST-RESULTS.md), bug 6:

> AI replies were truncated at 2500 tokens and discarded - limit raised to 8000, replies shortened, truncated output is salvaged, empty replies fall back to the next model.

What this taught me about tokens:
1. **Output tokens count too.** The model ran out of its 2,500-token *output* budget partway through the JSON object. A JSON object without its closing braces does not parse, so the whole answer was lost.
2. **I fixed it in three places at once:**
   - *budget:* `max_tokens` raised to 8000;
   - *prompt:* the prompt now asks for shorter replies: "max 6, each with at most 2 short evidence lines and explanation under 60 words. Keep the whole reply compact." and "Narrative: max 10 steps";
   - *code:* if the JSON is broken, the `"summary"` field is pulled out with a regex (L1656-1662). Empty replies fall through to the next model.
3. **I use input tokens efficiently.** Lines are deduplicated with an `xN` counter instead of being repeated, each line is truncated to 220 characters, the number of findings is capped, and there is a hard character budget. Redaction swaps public IPs and e-mails for short placeholders (`IP-1`, `EMAIL-1`). This is for privacy, but it also keeps tokens short.

## Deliverable: tokenization concepts as applied in my tool

| Concept | How it shows up in LogSentinel |
|---|---|
| Token ≠ character ≠ word | The budget is set in *characters* (`--digest-chars`) because the free models use different tokenizers. I estimate tokens at about 4 chars/token. |
| Context window = input + output | About 3.8k input tokens plus up to 8k output tokens fits comfortably in the 32k-context fallback models the tool prefers (AI-integration doc: "7-35B preferred, 32k context"). |
| Output limit truncation | The 2,500-token bug: a valid answer was cut off and lost. Fixed by raising the cap, shortening the prompt's requested output, and salvaging partial output. |
| Data reduction before prompting | Deduplication, per-line truncation, top-30 findings, and a hard character cap. |
| Cost/latency | Free endpoints are slow ("wait 1-3 min, gives up after 2.5 min"). Smaller digests mean faster replies. |

## To complete in the lab

1. Run one AI analysis on the host (or on the synthetic samples, which contain no personal data):
   ```powershell
   cd tools\logsentinel
   python make_samples.py
   python logsentinel.py --logs samples --out samples\report_ai.html
   ```
2. In the OpenRouter dashboard, open **Activity**. It lists every request with its prompt (input) tokens and completion (output) tokens. Screenshot that row.
3. Optional cross-check: save the digest text (or the prompt you pasted in a chat) and count it with the OpenAI tokenizer page or `tiktoken` (see [exports/README.md](exports/README.md)).
4. Record the numbers:

| Run (date/time) | Model | Input tokens (measured) | Output tokens (measured) | Total | Screenshot |
|---|---|---|---|---|---|
| | | | | | [ ] `screenshots/R1_openrouter_token_usage.png` |
| | | | | | [ ] |

5. Optional: the 3 prompt iterations in [Rubric 4](Rubric_4_Prompt_Design_and_Iteration.md) also add up. Record their token counts in the [session log](exports/README.md#session-log).

## Sources

- [`tools/logsentinel/logsentinel.py`](../tools/logsentinel/logsentinel.py): `build_digest` L1593-1618, `SYSTEM_PROMPT` L1621-1634, `ask_ai` L1637-1677, `--digest-chars` L1937
- [`tools/logsentinel/TEST-RESULTS.md`](../tools/logsentinel/TEST-RESULTS.md): bug 6
- [`tools/logsentinel/README.md`](../tools/logsentinel/README.md): privacy and AI second opinion
- [`learning/_Documentation of AI Integration in the Home Lab.pdf`](../learning/_Documentation%20of%20AI%20Integration%20in%20the%20Home%20Lab.pdf): report history, model choice
