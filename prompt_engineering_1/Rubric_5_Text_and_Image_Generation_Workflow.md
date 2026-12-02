# Rubric 5: Text and Image Generation Workflow

## Rubric requirement (verbatim)

> Text and Image Generation Workflow: at least 2 instances of text generation and 2 instances of image generation by the AI.

## Status summary

| Sub-requirement | Status | Where |
|---|---|---|
| Text generation #1: AI executive summary, LogSentinel run 2026-11-23 (real) | 🟡 | Cited in the [AI-integration doc](../learning/_Documentation%20of%20AI%20Integration%20in%20the%20Home%20Lab.pdf). Text not attached yet. |
| Text generation #2: AI summary + attack narrative, sample-data test (real) | 🟡 | [TEST-RESULTS.md](../tools/logsentinel/TEST-RESULTS.md). Text not attached yet. |
| Text generation T1/T2 (chat prompts below) | ⬜ | Prompts written, not run |
| Image generation I1: OPNsense LAN/DMZ network illustration | ⬜ | Prompt written, not run |
| Image generation I2: security-awareness poster | ⬜ | Prompt written, not run |
| Related (not image-model output): 3 Claude-made SVG diagrams | ✅ as code generation | [`Claude outputs/`](../Claude%20outputs/) |

## Evidence from my lab

### Real text generation (LogSentinel)

| # | Date | Model | What was generated | Where the output is |
|---|---|---|---|---|
| 1 | 2026-11-23 16:27 | Nemotron 3 Ultra | Executive summary: no compromise; one High finding "Platform crypto/TPM subsystem degradation"; PushNotification/LiveId/AppX warnings as over-reported noise | Report on my host (not in repo, contains host data). Summary paraphrased in the AI-integration doc. |
| 2 | 2026-11-06 (sample test) | Nemotron 3 Ultra | "a summary, an attack narrative and extra findings" for the **synthetic** attack (203.0.113.50 → 192.168.1.10) | `samples/report_ai.html` on my machine (not in repo) |

### About the SVG diagrams

The three files in [`Claude outputs/`](../Claude%20outputs/) are diagrams that Claude **wrote as SVG code** (text that a browser draws). They are not from an image-generation model (such as DALL-E/GPT-Image, Imagen or Midjourney), so I do **not** count them as the two image-generation instances. They count as code/text generation ([Rubric 3](Rubric_3_Multimodal_AI_Task_Execution.md)).

## Deliverable: generation prompts

Save every output in [`outputs/`](outputs/) using the file names given. Tools I can use: ChatGPT (text + image generation), Claude (text), Gemini or Microsoft Copilot/Designer (image).

### T1: Text: portfolio case-study paragraph for LogSentinel

```text
Role: You are a technical writer for a cybersecurity student portfolio.
Facts (use only these): LogSentinel is a single-file Python 3.8+ tool (v1.0, about 2,000 lines, no external dependencies). It discovers security-tool logs on Windows, macOS, Linux and OPNsense/pfSense, merges them into one timeline, runs 29 regex rules plus brute-force, port-scan and cross-tool IP correlation checks, and writes a self-contained HTML report. Optionally it sends a redacted digest to a free OpenRouter LLM for a second opinion; AI findings are tagged "AI - verify". Tested on synthetic attack data (175 events, 22 findings) and on my Windows 11 host (no compromise found; TPM/BitLocker health issues surfaced).
Task: Write a 120-150 word case-study paragraph for my portfolio "Projects" page.
Constraints: First person, professional, no marketing hype, do not add features or numbers that are not in the facts.
```
Save as `outputs/R5_T1_logsentinel_case_study.md`.

### T2: Text: security-awareness message (based on my Week 5 findings)

```text
Role: You are a security awareness trainer.
Facts: In my home lab I captured FTP (port 21) and HTTP Basic Auth (port 80) logins with Wireshark and rated Telnet (23), FTP (21) and HTTP Basic Auth (80) as High findings, because all three send usernames and passwords in cleartext. The HTTP Basic header was only Base64-encoded and decoded instantly.
Task: Write a short awareness message for non-technical staff (max 120 words) and 3 do/don't bullet points.
Constraints: Plain language, no fear-mongering, recommend SSH, SFTP/FTPS and HTTPS as the safe alternatives. Do not include any real credentials.
```
Save as `outputs/R5_T2_cleartext_awareness.md`.

### I1: Image: network diagram illustration of my OPNsense LAN/DMZ lab

```text
Create a clean, flat-style network diagram illustration, 16:9, white background, labelled clearly.
Top: a cloud labelled "Internet". Below it a firewall icon labelled "OPNsense firewall" with three interfaces:
- "WAN em0 - NAT Network 10.0.2.4" going up to the Internet,
- "LAN em1 - 192.168.10.1/24" going left to a laptop labelled "Kali Linux 192.168.10.10 (analyst)",
- "DMZ em2 - 192.168.20.1/24" going right to a server labelled "Ubuntu 192.168.20.10 (web / SSH)".
Draw a green arrow from Kali to Ubuntu labelled "allowed: TCP 22, 80, ICMP" and a red crossed arrow from Ubuntu back to Kali labelled "blocked: DMZ -> LAN".
Put a dashed box around everything labelled "VirtualBox on Windows host". Use a blue/grey palette, readable sans-serif labels, no extra devices.
```
Save as `outputs/R5_I1_opnsense_lan_dmz.png`. Check: are all IPs and labels spelled correctly? (Image models often garble text. If they do, note it as a hallucination in [Rubric 2](Rubric_2_AI_Hallucination_Management.md).)

### I2: Image: security-awareness poster

```text
Design a portrait A4 security-awareness poster for an office.
Headline at top in large bold letters: "If it's not encrypted, it's a postcard."
Central illustration: a postcard with a padlock that is open, passing between two computers, and a magnifying glass reading it.
Bottom: three short tips with icons: "Use SSH, not Telnet", "Use SFTP, not FTP", "Look for HTTPS".
Style: modern flat illustration, high contrast, navy and orange, lots of white space, no small print, no logos or brand names.
```
Save as `outputs/R5_I2_awareness_poster.png`.

### Results (fill in after running)

| ID | Type | Tool / model | Date | Prompt version | Output file | Accuracy check (text errors, invented details) | Tweak made / re-run? |
|---|---|---|---|---|---|---|---|
| T1 | Text | | | | `outputs/R5_T1_logsentinel_case_study.md` | | |
| T2 | Text | | | | `outputs/R5_T2_cleartext_awareness.md` | | |
| I1 | Image | | | | `outputs/R5_I1_opnsense_lan_dmz.png` | | |
| I2 | Image | | | | `outputs/R5_I2_awareness_poster.png` | | |

## To complete in the lab

- [ ] Run T1 and T2 in a chat tool and save the text to `outputs/`.
- [ ] Run I1 and I2 in an image-capable tool and save the PNGs to `outputs/`.
- [ ] If an image has garbled labels, re-run it with a refined prompt (e.g. "use exactly these labels, spelled exactly") and record both versions.
- [ ] Screenshot the generation screen for one text and one image: `screenshots/R5_text_generation.png`, `screenshots/R5_image_generation.png`.
- [ ] Optional: screenshot the AI summary of the 2026-11-23 report to attach text instance #1 (mask personal data).
- [ ] Export the chats ([exports/README.md](exports/README.md)).

## Sources

- [`tools/logsentinel/TEST-RESULTS.md`](../tools/logsentinel/TEST-RESULTS.md)
- [`learning/_Documentation of AI Integration in the Home Lab.pdf`](../learning/_Documentation%20of%20AI%20Integration%20in%20the%20Home%20Lab.pdf)
- [`Claude outputs/`](../Claude%20outputs/)
- Lab facts used in the prompts: [Week 9 Day 4](../Network_Lab/documents/home%20lab%203-month%20project%20week%209/Home%20Lab%20Project%20Week%209,%20Day%204.pdf) (topology and rules); Week 5 Day 4 (cleartext findings)
