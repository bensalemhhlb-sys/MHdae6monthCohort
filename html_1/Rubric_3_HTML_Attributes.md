# Rubric 3 - Enrich User Experience with HTML Attributes

## Rubric requirement (verbatim)
> Enrich User Experience with HTML Attributes: minimum of 7 distinct attributes.

## Status summary
| Requirement | Result | Status |
|---|---|---|
| >= 7 distinct attributes | 15 in index.html, 14 in lab.html (16 across both; `scope` is only in lab.html) | ✅ |
| DevTools screenshot | `screenshots/R3_attributes_devtools.png` | ⬜ |

## Evidence from my lab
Counted with a Python `html.parser` script over the real files.

| Attribute | Example (index.html line) | What it does for the user |
|---|---|---|
| `lang` | L2 `<html lang="en">` | Screen readers use the right language |
| `charset` | L4 `<meta charset="UTF-8">` | Arrow and copyright characters render correctly |
| `name` + `content` | L5-6 viewport and description meta | Mobile scaling; search result summary |
| `rel` + `href` | L8 `<link rel="stylesheet" href="style.css">` | Loads the stylesheet |
| `class` | L11 `class="site-header"` | Hook for CSS styling |
| `id` | L11 `id="top"`, L40 `id="tools"` | Anchor targets for "Back to top" and in-page nav |
| `src` + `alt` | L13 | Image path; text alternative for screen readers / broken image |
| `width` | L13 `width="120"` | Reserves space, avoids layout shift |
| `title` | L13, L19 | Tooltip on hover |
| `aria-label` | L16 `<nav aria-label="Main navigation">` | Names the navigation landmark |
| `aria-current` | L18 `aria-current="page"` | Marks the active page (also styled in CSS) |
| `target` | L59 `target="_blank"` | Opens the external GitHub link in a new tab |
| `rel` (link) | L59 `rel="noopener noreferrer"` | Security: the new tab cannot control this page |
| `scope` | lab.html L35 `<th scope="col">` | Table headers are read correctly by screen readers |

## Deliverable
Security note: every `target="_blank"` link is paired with `rel="noopener noreferrer"` to prevent reverse tabnabbing.

## To complete in the lab
- [ ] Screenshot: `R3_attributes_devtools.png` - DevTools Elements panel with the `<img>` and `<nav>` selected so their attributes are visible.

## Sources
- [site/index.html](site/index.html), [site/lab.html](site/lab.html)
