# Zhimin Wang · Research portfolio

The existing GitHub Pages homepage, redesigned locally in October 2026 and revised to a compact academic layout following user feedback. Plain HTML, CSS, and JavaScript; self-hosted fonts; no package installation or network dependency required.

## Build and preview

```sh
python3 tools/build.py
python3 tools/preview.py --port 4173
```

Open http://127.0.0.1:4173. The build validates local files, anchors, image metadata, and duplicate IDs, then writes a clean `dist/`. It includes the three existing page routes and CV files. The preview binds to loopback only and disables directory listings.

The robot navigation demo is served from `assets/videos/elf-demo-720p.mp4`, with a poster in `assets/images/` and scene descriptions in `assets/videos/`. The video loads when a visitor clicks Play or a chapter, uses native controls, begins muted, and has no autoplay. The original `local-media/` copies remain Git-ignored and excluded from the static build and Jekyll.

GitHub Pages builds the existing `main` branch at `/` using Jekyll. Internal source and publication notes remain local in `docs/CONTENT_AND_RELEASE.md`.

## Presentation

A compact profile and news list lead into five consistent paper blocks. Each paper has a small square thumbnail container, complete figure shown with `object-fit: contain`, title, authors, venue or submission status, and a short TL;DR. Thumbnails open a full-size dialog. Unpublished projects and their navigation entries are omitted from the public page.

## Editing

- `index.html`: factual profile, five publication rows, playable demo module, and contact details.
- `styles.css`: compact academic layout, responsive square paper thumbnails, focus indicators, reduced motion and print styles.
- `site.js`: mobile menu, native figure dialog, section highlighting, lazy demo loading and chapter selection.
- `assets/images/`: compressed, source-derived portrait and paper figures.
- `assets/fonts/`: self-hosted font files and their OFL licenses; the page uses DM Sans.
- `assets/videos/elf-demo-720p.mp4`: public 720p demo, approximately 28 MB, with a WebP poster and English scene descriptions.
- `awards.html`, `zhIndex.html`: retained entry routes, directing visitors to the relevant homepage sections. The former awards page contained another person’s template material and missing assets; its content is replaced with the honors verified in the original homepage.

All original homepage section anchors remain: `home`, `about`, `news`, `research`, `education`, `publication`, `experience`, `awards`, `service`, and `contact`. All original active external research/advisor links and the current CV download path are retained. Old PDFs and original portrait remain in the repository.

The previous W3CSS, Feather, Google Fonts CDN, and analytics scripts are removed from the page. Styling and interactions run locally without those services. There is no new tracking or form service.
