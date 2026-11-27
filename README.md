# Mdihni Advisory — website (edition 12, November 2026)

Static bilingual website for mdihni.com. No build tools, backend, cookies, storage or trackers.

## Structure

- English source pages in the root, Dutch in `nl/`: home (`index`), services, approach, about, working-capital (calculator), contact, privacy, disclaimer, 404.
- `assets/site.css` — the single stylesheet: navy and white, with sections switching theme via `.theme-dark`, `.theme-deep`, `.theme-light` and `.theme-paper`. Page-to-page fades use CSS View Transitions where the browser supports them.
- `assets/site.js` — mobile menu, header state, header that hides while reading down, calm section reveals (opacity/transform only, honours reduced motion), copy-to-clipboard on the contact page, working capital calculator. Smooth wheel scrolling via a pinned local Lenis 1.3.26 (assets/vendor, MIT); touch and reduced-motion keep native scrolling.
- Images: `hero-1100/1600.webp`, `courtyard-720/1200.webp`, `facade-1000.webp` (real photos of the Fontys Eindhoven entrepreneurial environment in a navy duotone; not Mdihni property; colour originals are outside the repository), `monogram-light.webp`, `social-cover.jpg`.
- `scripts/compose-pages.py` — regenerates all 18 source pages from one template and the EN/NL texts (`python scripts/compose-pages.py .`). Edit texts there to keep header, footer and both languages consistent; it overwrites the page files.
- `scripts/prepare-pages.py` — publishing step used by the workflow: clean routes (`/services/`, `/nl/diensten/`, `/working-capital/`, `/nl/werkkapitaal/` …), legacy `.html` redirects that keep query and hash, srcset rewriting, link check, and a guard that the retired team photo is never published.

## Content rules

- No team, clients, testimonials, credentials, prices or results are claimed. The former team photo was removed (Nov 2026) and must not return.
- The sample monthly report and calculator defaults are clearly marked as fictional.
- Workspace wording: "Mdihni werkt momenteel vanuit een werkruimte binnen de ondernemersomgeving van Fontys Eindhoven." Meetings by appointment only.
- There is no contact form: the contact page offers direct email, telephone and copy actions.

## Run locally

    python scripts/prepare-pages.py
    python -m http.server 8001 --directory _site

Open http://localhost:8001/home/ and /nl/home/.

## Publish

Pushing to `main` runs `.github/workflows/pages.yml` (GitHub Pages, custom domain mdihni.com set in Pages settings). The workflow changes no DNS; STRATO mail records stay untouched.
