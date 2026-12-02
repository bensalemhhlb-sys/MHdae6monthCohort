# Rubric 4 - Facilitate Web Navigation with Hyperlinks

## Rubric requirement (verbatim)
> Facilitate Web Navigation with Hyperlinks: at least 1 hyperlink to a separate page.

## Status summary
| Link | Location | Type | Status |
|---|---|---|---|
| Home -> Lab Network | index.html L19 (nav), L36 (button), L82 (footer) | Separate page (relative `lab.html`) | ✅ |
| Lab Network -> Home | lab.html L18 (nav), L54, L60 | Separate page (relative `index.html`) | ✅ |
| Tools / Build Steps / Back to top | index.html L20-21, L82 | In-page anchors (`#tools`, `#build`, `#top`) | ✅ |
| LogSentinel on GitHub | index.html L58-59 | External, new tab | ✅ |
| Screenshot of navigation working | `screenshots/R4_lab_page.png` | | ⬜ |

## Evidence from my lab
- Two real HTML pages link to each other in both directions with relative paths, so the site works when opened from disk or hosted on GitHub Pages.
- My existing GitHub Pages portfolio ([../docs/](../docs/)) also links between separate pages (about, projects, contact) from its `<nav>`.

## To complete in the lab
- [ ] Open `html_1/site/index.html`, click **Lab Network**.
- [ ] Screenshot: `R4_lab_page.png` with the address bar showing `.../lab.html`.
- [ ] Click **Back to the home page** to confirm the return link.

## Sources
- [site/index.html](site/index.html), [site/lab.html](site/lab.html), [../docs/index.md](../docs/index.md)
