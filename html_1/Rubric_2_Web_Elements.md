# Rubric 2 - Design Interactive Web Elements

## Rubric requirement (verbatim)
> Design Interactive Web Elements: at least 1 'a', 1 'div', 1 'img', and 1 'ul' or 'ol'.

## Status summary
| Element | Count (index.html / lab.html) | Example line | Status |
|---|---|---|---|
| `a` | 8 / 5 | index.html L19 `<a href="lab.html" ...>` | ✅ |
| `div` | 4 / 2 | index.html L42 `<div class="card-grid">`, L43 `<div class="card">` | ✅ |
| `img` | 1 / 1 | index.html L13 logo with `alt` and `width` | ✅ |
| `ul` | 3 / 2 | index.html L17 (nav list), L45 and L54 (tool lists) | ✅ |
| `ol` | 1 / 0 | index.html L69 (ordered lab build steps) | ✅ |
| Extra: `table` | 0 / 1 | lab.html L32 (OPNsense interfaces, with `caption`, `thead`, `th scope`) | ✅ |
| Browser screenshot | | `screenshots/R2_elements.png` | ⬜ |

## Evidence from my lab
- The `ul` lists name my real tools: VirtualBox (earlier UTM), Kali, Ubuntu Server, OPNsense, Nmap, Wireshark/tcpdump and my LogSentinel tool.
- The `ol` lists the real order I built the lab in (UTM ping/nmap, VirtualBox + ufw fix, cleartext capture, OPNsense LAN/DMZ, rule verification).
- The `div.card` elements turn the two tool lists into responsive cards (CSS grid in [site/style.css](site/style.css)).
- The `img` reuses the logo from my GitHub Pages site (`docs/assets/images/dae_logo_color.jpeg`).
- Interactive parts: navigation links, a button-style link, hover colours, and an external link that opens in a new tab.

## Deliverable
See [site/index.html](site/index.html) sections `#tools` (L40-65) and `#build` (L67-77), and the table in [site/lab.html](site/lab.html) L31-43.

## To complete in the lab
- [ ] Screenshot: `R2_elements.png` showing the Tools cards and Build Steps list in the browser.

## Sources
- [site/index.html](site/index.html), [site/lab.html](site/lab.html), [site/style.css](site/style.css)
