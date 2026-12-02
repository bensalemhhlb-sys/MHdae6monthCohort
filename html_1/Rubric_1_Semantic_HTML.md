# Rubric 1 - Structure Content with Semantic HTML

## Rubric requirement (verbatim)
> Structure Content with Semantic HTML: include 'header', 'main', 'footer', and 'nav'.

## Status summary
| Sub-requirement | Status | Where |
|---|---|---|
| `header` | ✅ | [site/index.html](site/index.html) L11-24; [site/lab.html](site/lab.html) L11-22 |
| `nav` | ✅ | index.html L16-23 (`aria-label="Main navigation"`); lab.html L16-21 |
| `main` | ✅ | index.html L26-78; lab.html L24-56 |
| `footer` | ✅ | index.html L80-83; lab.html L58-61 |
| Browser screenshot | ⬜ | `screenshots/R1_index_page.png`, `screenshots/R1_devtools_elements.png` |

## Evidence from my lab
- The pages use landmark elements instead of generic `div`s for page structure: the logo and menu live in `<header>`, the menu is a `<nav>` with an accessible label, all page content is inside one `<main>`, and the copyright/back-to-top links are in `<footer>`.
- Inside `<main>`, content is split into `<section>` elements with a correct heading order (`h1` -> `h2` -> `h3`).
- Tag balance was checked with Python's `html.parser`: 0 mismatched and 0 unclosed tags in both pages.
- Supporting: my GitHub Pages portfolio ([../docs/index.md](../docs/index.md)) already uses `<nav aria-label="Portfolio navigation">`, but had no `header`/`main`; this project adds them.

## Deliverable
Skeleton used by both pages:
```html
<body>
  <header class="site-header" id="top"> logo + <nav aria-label="Main navigation">...</nav> </header>
  <main id="content"> <section>...</section> </main>
  <footer class="site-footer">...</footer>
</body>
```
Why semantic tags: screen readers can jump between landmarks, search engines understand the page outline, and the CSS stays simple.

## To complete in the lab
- [ ] Open `html_1/site/index.html` in a browser.
- [ ] Screenshot: `R1_index_page.png` (whole page).
- [ ] Press F12 > Elements, collapse the `<body>` children so `header`, `main`, `footer` are visible. Screenshot: `R1_devtools_elements.png`.

## Sources
- [site/index.html](site/index.html), [site/lab.html](site/lab.html)
- [../docs/index.md](../docs/index.md)
