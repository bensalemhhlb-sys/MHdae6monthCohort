# HTML 1

**Course:** HTML 1 - DAE 6-month Cybersecurity Cohort, Semester 6 (11/09/26 - 12/03/26)
**Student:** Mostafa Hirch

**Project:** a small hand-written, plain HTML + CSS portfolio for my cybersecurity home lab (no framework, no generator).

| File | Purpose |
|---|---|
| [site/index.html](site/index.html) | Home page: header with logo and nav, sections about the lab, list of tools, ordered build steps, footer |
| [site/lab.html](site/lab.html) | Second page: OPNsense WAN/LAN/DMZ segmentation table and key firewall rules, links back home |
| [site/style.css](site/style.css) | Shared stylesheet (responsive header, cards, table) |
| [site/images/dae_logo_color.jpeg](site/images/dae_logo_color.jpeg) | Logo, copied from my GitHub Pages portfolio (`docs/assets/images/`) |

**How to view:** open `html_1/site/index.html` in any browser (double-click it), then click **Lab Network**. No server is needed. All content is real facts from my home lab write-ups (UTM/VirtualBox, Kali, Ubuntu, OPNsense LAN/DMZ, Nmap, Wireshark, LogSentinel).

## Rubric scorecard

Line numbers verified against the files (checked with a Python `html.parser` script: every tag balances, no unclosed elements).

| # | Criterion | Status | Document | Key evidence (file:line) |
|---|---|---|---|---|
| 1 | Structure Content with Semantic HTML (`header`, `main`, `footer`, `nav`) | ✅ | [Rubric_1_Semantic_HTML.md](Rubric_1_Semantic_HTML.md) | index.html: `<header>` L11-24, `<nav>` L16-23, `<main>` L26-78, `<footer>` L80-83 (same structure in lab.html L11, L16, L24, L58) |
| 2 | Design Interactive Web Elements (>=1 `a`, `div`, `img`, `ul`/`ol`) | ✅ | [Rubric_2_Web_Elements.md](Rubric_2_Web_Elements.md) | index.html: `a` L18-21/L36, `div` L12/L42-52, `img` L13, `ul` L17/L45/L54, `ol` L69; lab.html adds a `table` L32 |
| 3 | Enrich User Experience with HTML Attributes (>=7 distinct) | ✅ | [Rubric_3_HTML_Attributes.md](Rubric_3_HTML_Attributes.md) | 15 distinct attributes in index.html: lang, charset, name, content, rel, href, class, id, src, alt, width, title, aria-label, aria-current, target |
| 4 | Facilitate Web Navigation with Hyperlinks (>=1 link to a separate page) | ✅ | [Rubric_4_Hyperlinks.md](Rubric_4_Hyperlinks.md) | index.html L19, L36, L82 -> `lab.html`; lab.html L18, L54, L60 -> `index.html`; external link L58-59 |

Supporting evidence: my published GitHub Pages portfolio in [../docs/](../docs/) ([index.md](../docs/index.md), [about.md](../docs/about.md), [projects.md](../docs/projects.md), [contact.md](../docs/contact.md)) already uses raw HTML inside Markdown: `<nav aria-label="Portfolio navigation">`, `<div class="dae-brand">`, `<img ... alt="dae logo">` and links between separate pages. An earlier `website.html` (added in commit `2605518`, later removed) had `nav`, `footer`, sections and a form, but no `header`, `main` or `img` - this new project fixes those gaps.

## Remaining work (student)

- [ ] Open `site/index.html` and `site/lab.html` in a browser and review the wording.
- [ ] Screenshot: `screenshots/R1_index_page.png` (full home page in the browser)
- [ ] Screenshot: `screenshots/R1_devtools_elements.png` (DevTools > Elements showing header/nav/main/footer)
- [ ] Screenshot: `screenshots/R4_lab_page.png` (lab.html after clicking the Lab Network link)
- [ ] Optional: run the files through https://validator.w3.org/#validate_by_upload and screenshot the result.
- [ ] Optional: publish by copying `site/` into `docs/` for GitHub Pages.
