"""Validate and build the public static site. No network or third-party packages."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import json
import re
import shutil

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / 'dist'
PAGES = ['index.html', 'zhIndex.html', 'awards.html']
BLOG_PAGES = sorted(path.relative_to(ROOT) for path in (ROOT / 'blogs').rglob('*.html'))

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.links, self.images = [], [], []
        self.h1s = 0
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs:
            self.ids.append(attrs['id'])
        for attr in ('src', 'href', 'data-figure'):
            if attrs.get(attr):
                self.links.append(attrs[attr])
        if tag == 'img':
            self.images.append(attrs)
        self.h1s += tag == 'h1'

def build():
    errors = []
    for name in [*PAGES, *BLOG_PAGES]:
        page = Page()
        page.feed((ROOT / name).read_text())
        if name == 'index.html':
            for match in re.findall(r'url\([\"\']?([^\)\"\']+)', (ROOT / 'styles.css').read_text()):
                page.links.append(match)
        if len(page.ids) != len(set(page.ids)):
            errors.append(f'{name}: duplicate IDs')
        if page.h1s != 1:
            errors.append(f'{name}: expected one h1')
        for image in page.images:
            if not image.get('alt') or not image.get('width') or not image.get('height'):
                errors.append(f'{name}: image needs alt and dimensions')
        for link in page.links:
            url = urlsplit(link)
            if url.scheme or url.netloc:
                continue
            if not url.path:
                if url.fragment and url.fragment not in page.ids:
                    errors.append(f'{name}: missing anchor {link}')
            else:
                path = unquote(url.path)
                base = ROOT if path.startswith('/') else (ROOT / name).parent
                target = base / path.lstrip('/')
                if target.is_dir():
                    target = target / 'index.html'
                if not target.is_file():
                    errors.append(f'{name}: missing file {link}')
    demo_files = ['assets/videos/elf-demo-720p.mp4', 'assets/videos/elf-captions.vtt', 'assets/images/elf-poster.webp']
    for name in demo_files:
        if not (ROOT / name).is_file():
            errors.append(f'Demo: missing file {name}')
    video = ROOT / demo_files[0]
    if video.is_file() and video.stat().st_size >= 100_000_000:
        errors.append('Demo: video exceeds the GitHub 100 MB file limit')
    if errors:
        raise SystemExit('\n'.join(errors))
    # Recreate only this generated directory, never source files.
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir()
    for name in [*PAGES, 'styles.css', 'site.js']:
        shutil.copy2(ROOT / name, DIST / name)
    for name in ['assets', 'pdf', 'blogs']:
        shutil.copytree(ROOT / name, DIST / name)
    # Unpublished project details must never enter the public web output.
    public_text = '\n'.join(p.read_text() for p in DIST.rglob('*') if p.suffix in {'.html', '.css', '.js', '.svg', '.vtt'})
    for withheld in ['NavForge', 'Mind2Act', 'BeliefNav', 'Ongoing Project', 'directions-title']:
        assert withheld.lower() not in public_text.lower(), f'Unpublished content found: {withheld}'
    # The previously private source directory must stay out of the public artifact.
    assert not (DIST / 'local-media').exists()
    assert all((DIST / name).is_file() for name in demo_files)
    files = [p for p in DIST.rglob('*') if p.is_file()]
    report = {'pages': len(PAGES) + len(BLOG_PAGES), 'files': len(files), 'bytes': sum(p.stat().st_size for p in files), 'demo_media_included': True, 'private_media_included': False, 'local_links': 'passed', 'unpublished_content': 'absent'}
    print(json.dumps(report, indent=2))

if __name__ == '__main__':
    build()
