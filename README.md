# Zhimin Wang · Research portfolio

The GitHub Pages homepage uses plain HTML, CSS, JavaScript and self-hosted fonts. Building it requires only Python 3.

## Build and preview

```sh
python3 tools/build.py
python3 tools/preview.py --port 4173
```

Open http://127.0.0.1:4173. The build validates local files, anchors, image metadata, and duplicate IDs, then writes a clean `dist/`. It includes the homepage, the two legacy routes, the contents of `blogs/` and the CV files. Directory links resolve to `index.html` and the preview supports video seeking with HTTP range requests. The preview binds to loopback only and disables directory listings.

The robot navigation demo is served from `assets/videos/elf-demo-720p.mp4`, with a poster in `assets/images/` and scene descriptions in `assets/videos/`. The video loads when a visitor clicks Play or a chapter, uses native controls, begins muted, and has no autoplay. The original `local-media/` copies remain Git-ignored and excluded from the static build and Jekyll.

GitHub Pages builds the existing `main` branch at `/` using Jekyll. Internal source and publication notes remain local in `docs/CONTENT_AND_RELEASE.md`.

## Presentation

The homepage links directly to [News](https://zhiminwangss.github.io/#news) on desktop and mobile. The feed shows the five latest updates. Visitors can expand older entries or filter by Blogs and Publications. These filters only affect News. All entries are ordinary HTML links and remain available without JavaScript. The portrait animation and smooth scrolling respect reduced motion preferences. The theme switch stores the selected mode locally in the browser.

The [Blogs](https://zhiminwangss.github.io/#blogs) section presents illustrated links to the articles. [Publications](https://zhiminwangss.github.io/#publication) lists five papers. Filter by acceptance status using each article’s `data-status` attribute. Update the counts in `.paper-summary` when adding or accepting a paper. Each paper has a cropped thumbnail with a conference badge for accepted papers, matching the text height with `object-fit: cover` on desktop, title, authors, venue or submission status, and a short TL;DR. Thumbnails open a full-size dialog. Unpublished projects and their navigation entries are omitted from the public page.

The homepage and articles use a centered 60% column on desktop, capped at 1344px. The Real2Sim article and the separate GitHub Pages projects `twin-as-policy` and `navigation-weight-editing` share `/assets/reader.css`, `/assets/zw.svg`, the fonts and the cover images from this repository. Publish new shared assets here before referring to them from the other projects.

## Adding a post

1. Add a local article under `blogs/<slug>/index.html` or use the full published URL for another GitHub Pages project.
2. In `index.html`, copy an existing `a.post` inside `#blogs` and update its link, language, date, title and cover. Keep entries in reverse chronological order. The list is curated manually.
3. Copy a `li[data-news="blog"]` in `#news-list` and set the same link, title and date. Insert it in chronological order, newest first.
4. Use a wide WebP cover with the main subject near the center so it stays visible on mobile. Rebuild and open the link in the preview.

## Editing

- `index.html`: profile, blog links, research news, five publication rows, playable demo module, and contact details.
- `styles.css`: responsive layout, portrait flight path, light and dark colors, focus indicators, reduced motion and print styles.
- `site.js`: navigation, theme switch, news and publication filters, Douyin QR preview, native figure dialog, lazy demo loading and synchronized chapter highlighting.
- `assets/images/`: compressed portrait and paper figures, plus AI-generated editorial illustrations for the three blog links.
- `assets/fonts/`: self-hosted font files and their OFL licenses; the homepage uses Newsreader and DM Sans.
- `assets/videos/elf-demo-720p.mp4`: public 720p demo, approximately 28 MB, with a WebP poster and English scene descriptions.
- `awards.html`, `zhIndex.html`: retained entry routes, directing visitors to the relevant homepage sections. The former awards page contained another person’s template material and missing assets; its content is replaced with the honors verified in the original homepage.

All original homepage section anchors remain: `home`, `about`, `news`, `research`, `education`, `publication`, `experience`, `awards`, `service`, and `contact`. All original active external research/advisor links and the current CV download path are retained. Old PDFs and original portrait remain in the repository.

The previous W3CSS, Feather, Google Fonts CDN, and analytics scripts are removed from the page. Styling and interactions run locally without those services. There is no new tracking or form service.

The MMLab@SIGS logo is sourced from [Yuzhi Huang’s website](https://yu2hi13.github.io/images/mmlab-sigs-logo.png). The owner supplied the Douyin code and the sketch for the tab and header icon. Keep `assets/zw.svg` synchronized with `assets/favicon.svg` for existing blog links.
