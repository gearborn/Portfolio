# Design system

## Idea
An editorial portfolio for a film and television professional. The page is white and quiet; the artwork carries the color. The one signature is the **credits layout**: role set to the right, title to the left, as in end titles. The greens come from the *Terrestrial* poster.

## Color (tokens at the top of assets/site.css)
| Token | Use |
|---|---|
| `--white`, `--mist` | Page and alternate bands |
| `--ink`, `--soft` | Text, secondary text |
| `--green`, `--green-deep` | Buttons, footer, dark credit bands |
| `--rust` | Link hover, focus ring, step numbers. Nothing else |

No new colors, gradients, shadows or transparency effects.

## Type
Newsreader (headings, titles) and DM Sans (everything else), both self-hosted. Weight 500 for headings. Body 18px, 17px on phones, never under 15px. Sentence case everywhere.

## Layout
- 1320px container, `--gut` side padding, `--band` between sections.
- Heading on the left, content on the right (`.split`, `.rows`). Rules, not boxes.
- Square corners.
- Posters and cover art are shown whole, never cropped.

## Controls
`.btn` is filled for the main action and `.line` for the rest. At least 44px tall. One filled button per section. Focus is always visible.

## Motion
Color changes on hover, and artwork that follows the credit you point at on the home page. No scroll effects, carousels, rotating heroes or loading screens. `prefers-reduced-motion` turns transitions off.

## Accessibility
WCAG 2.2 AA is the target. One `h1` a page, real links and URLs, alt text for meaningful images, empty alt for repeats, menu works by keyboard, site works without JavaScript.

## Words
Plain and specific, first person. Say what Corey did, separately from what the production did. No invented numbers, clients or quotes. No em dashes, slogans in threes, or complaints about past employers.

## Do not add
Small labels above headings, decorative icons, pill shapes, bento grids, glass effects, stock or generated people, logo walls.
