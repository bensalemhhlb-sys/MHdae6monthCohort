# Rubric 3: Multimodal AI Task Execution

## Rubric requirement (verbatim)

> Multimodal AI Task Execution: AI completing tasks across at least 2 different domains: programming and scripting, data analysis, text composition, mathematical reasoning, language translation, or creative ideation.

## Status summary

| Domain | AI task | Status | Evidence |
|---|---|---|---|
| Data analysis | LLM triage of real Windows event-log digests (489 / 666 / 564 events) and of synthetic attack logs (175 events) | ✅ (cited) / 🟡 (AI output not attached) | Report history in the [AI-integration doc](../learning/_Documentation%20of%20AI%20Integration%20in%20the%20Home%20Lab.pdf); [TEST-RESULTS.md](../tools/logsentinel/TEST-RESULTS.md) |
| Text composition | The LLM writes a 3-6 sentence executive summary and a chronological attack narrative for every AI run | ✅ (cited) / 🟡 | `SYSTEM_PROMPT` schema `summary` / `narrative`; TEST-RESULTS: "produced a summary, an attack narrative and extra findings" |
| Programming and scripting (code generation) | Claude generated the network diagrams as SVG source code | ✅ | [`Claude outputs/`](../Claude%20outputs/) (3 `.svg` files), described as "Claude-made diagrams" in the AI-integration doc |
| Programming and scripting (my AI integration code) | I wrote the Python code that calls the LLM, validates its JSON, and merges it into the report | ✅ (my code, not AI output) | [`logsentinel.py`](../tools/logsentinel/logsentinel.py) L1496-1709 |
| Programming (AI writes a script) | Prompt P2 in Rubric 4 (OPNsense filter.log parser) | ⬜ | [Rubric 4](Rubric_4_Prompt_Design_and_Iteration.md) |

Three domains have real evidence. The remaining gap is attaching the AI's actual words (report screenshots).

## Evidence from my lab

### Domain 1: Data analysis (AI log triage)

LogSentinel sends a redacted digest of the collected logs to an OpenRouter model (default `nvidia/nemotron-3-ultra-550b-a55b:free`, see [`logsentinel.py`](../tools/logsentinel/logsentinel.py) L1497). The model's task is analytical: correlate events, find what the rules missed, and spot false positives.

| Run | Data | What the AI contributed (event counts from the AI-integration doc; details from my report files, which are not in the repo) |
|---|---|---|
| 2026-11-06 (test) | **Synthetic** attack logs from `make_samples.py` plus about 40 real Windows events | Summary, attack narrative, extra findings. It also flagged real host issues: Defender scans aborting, BitLocker error, Secure Boot update failure. |
| 2026-11-09 19:20 | Real host, 489 events | Secure Boot SBAT failure, VSS aborts (fallback model stealth/crouton-alpha) |
| 2026-11-14 17:28 | Real host, 666 events | WMI 5858 burst, BitLocker key error, Npcap service failure |
| 2026-11-23 16:27 | Real host, 564 events (0 crit / 1 high / 6 med / 11 low) | HIGH "Platform crypto/TPM subsystem degradation" (AI - verify); no compromise; PushNotification/LiveId/AppX marked as over-reported noise |

### Domain 2: Text composition

The JSON schema in `SYSTEM_PROMPT` makes the model *write* for a human reader:
- `"summary"`: "3-6 sentence executive summary: what happened, how serious, what to do first";
- `"narrative"`: "max 10 steps in chronological order", one sentence per phase;
- `"explanation"` and `"recommendation"` per finding.

The code puts the summary at the top of the report (`summary = red.restore(str(p["summary"])) + "\n\n" + summary`) and adds the narrative as a timeline.

### Domain 3: Programming and scripting (code generation)

The three diagrams in [`Claude outputs/`](../Claude%20outputs/) were produced by Claude **as SVG markup** (vector-graphics code). The AI wrote code, not pixels:
- [NetSec1_Incident_Response_Diagram.svg](../Claude%20outputs/NetSec1_Incident_Response_Diagram.svg)
- [NetSec1_Rubric6_Lab_Diagram.svg](../Claude%20outputs/NetSec1_Rubric6_Lab_Diagram.svg)
- [NetSec1_Wireshark_TCPStream_Diagram.svg](../Claude%20outputs/NetSec1_Wireshark_TCPStream_Diagram.svg)

My own integration code (not AI output, but it is the system that makes the AI do the tasks above): `load_key` (L1500-1516), `build_digest` (L1593-1618), `ask_ai` with model fallback and error handling (L1637-1677), `extract_json` (L1680-1689), `ai_to_findings` (L1692-1709).

## Deliverable: domain matrix

| | Data analysis | Text composition | Programming / scripting |
|---|---|---|---|
| Tool | LogSentinel → OpenRouter LLM | LogSentinel → OpenRouter LLM | Claude |
| Input | Log digest (~3.5k tokens, estimate) | Same digest | My description of the lab and diagram |
| Output | Findings JSON (severity, evidence, recommendation) | Executive summary, narrative | SVG source code |
| How I checked it | "AI - verify" tag; compared with event IDs | Read against the rule findings | Rendered in a browser; compared with the real topology |

## To complete in the lab

- [ ] Open the 2026-11-23 report (in `tools/logsentinel/reports/` on my machine, *not* in the repo). Screenshot the AI summary and the "AI - verify" finding, blurring the host name and any personal data: `screenshots/R3_logsentinel_ai_summary.png`, `screenshots/R3_ai_verify_finding.png`.
- [ ] Or, without personal data: run `python make_samples.py` then `python logsentinel.py --logs samples --out samples/report_ai.html` and screenshot the AI section: `screenshots/R3_sample_ai_narrative.png`.
- [ ] Run prompt P2 in [Rubric 4](Rubric_4_Prompt_Design_and_Iteration.md) (AI writes a Python parser) and save its output in `outputs/`.
- [ ] Optional: open one SVG in a text editor and screenshot the code next to the rendered image: `screenshots/R3_svg_code_vs_render.png`.

## Sources

- [`tools/logsentinel/logsentinel.py`](../tools/logsentinel/logsentinel.py)
- [`tools/logsentinel/TEST-RESULTS.md`](../tools/logsentinel/TEST-RESULTS.md)
- [`learning/_Documentation of AI Integration in the Home Lab.pdf`](../learning/_Documentation%20of%20AI%20Integration%20in%20the%20Home%20Lab.pdf)
- [`Claude outputs/`](../Claude%20outputs/)
