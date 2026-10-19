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
    for name in PAGES:
        page = Page()
        page.feed((ROOT / name).read_text())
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
            elif not (ROOT / unquote(url.path)).is_file():
                errors.append(f'{name}: missing file {link}')
    for match in re.findall(r'url\([\"\']?([^\)\"\']+)', (ROOT / 'styles.css').read_text()):
        if not (ROOT / match).is_file():
            errors.append(f'CSS: missing file {match}')
    if errors:
        raise SystemExit('\n'.join(errors))
    # Recreate only this generated directory, never source files.
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir()
    for name in [*PAGES, 'styles.css', 'site.js']:
        shutil.copy2(ROOT / name, DIST / name)
    for name in ['assets', 'pdf']:
        shutil.copytree(ROOT / name, DIST / name)
    # Unpublished project details must never enter the public web output.
    public_text = '\n'.join(p.read_text() for p in DIST.rglob('*') if p.suffix in {'.html', '.css', '.js', '.svg', '.vtt'})
    for withheld in ['NavForge', 'Mind2Act', 'BeliefNav', 'Ongoing Project', 'directions-title']:
        assert withheld.lower() not in public_text.lower(), f'Unpublished content found: {withheld}'
    # Private frames and video must never enter a public artifact.
    assert not (DIST / 'local-media').exists()
    assert not list(DIST.rglob('*.mp4'))
    assert not list(DIST.rglob('*.vtt'))
    assert not list((DIST / 'assets').rglob('*poster*'))
    files = [p for p in DIST.rglob('*') if p.is_file()]
    report = {'pages': len(PAGES), 'files': len(files), 'bytes': sum(p.stat().st_size for p in files), 'private_media_included': False, 'local_links': 'passed', 'unpublished_content': 'absent'}
    print(json.dumps(report, indent=2))

if __name__ == '__main__':
    build()
