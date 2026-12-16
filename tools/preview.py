"""Loopback-only preview with explicit private media mapping and HTTP range support."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit
import argparse
import functools
import json
import re

ROOT = Path(__file__).resolve().parents[1]

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--port', type=int, default=4173)
    parser.add_argument('--demo-source', type=Path)
    args = parser.parse_args()
    video = args.demo_source.resolve() if args.demo_source else None
    poster = ROOT / 'local-media/elf-poster.webp'
    captions = ROOT / 'local-media/elf-captions.vtt'
    available = bool(video and video.is_file() and poster.is_file())
    public_video = 'assets/videos/elf-demo-720p.mp4'
    media = {'/' + public_video: ROOT / 'dist' / public_video}
    if available:
        media.update({'/local-media/elf-demo.mp4': video, '/local-media/elf-poster.webp': poster, '/local-media/elf-captions.vtt': captions})

    class Handler(SimpleHTTPRequestHandler):
        def list_directory(self, path):
            self.send_error(404)
            return None

        def do_GET(self):
            self.route(False)

        def do_HEAD(self):
            self.route(True)

        def route(self, head):
            path = urlsplit(self.path).path
            if path == '/local-media/status':
                data = json.dumps({'available': available}).encode()
                self.send_response(200)
                self.send_header('Content-Type', 'application/json')
                self.send_header('Cache-Control', 'no-store')
                self.send_header('Content-Length', str(len(data)))
                self.end_headers()
                if not head:
                    self.wfile.write(data)
                return
            if path in media or path.startswith('/local-media/'):
                target = media.get(path)
                if target is None or not target.is_file():
                    self.send_error(404)
                    return
                size = target.stat().st_size
                start, end = 0, size - 1
                range_header = self.headers.get('Range')
                if range_header:
                    match = re.fullmatch(r'bytes=(\d+)-(\d*)', range_header)
                    if not match:
                        self.send_error(416)
                        return
                    start = int(match[1])
                    end = min(int(match[2]) if match[2] else end, end)
                    if start > end:
                        self.send_response(416)
                        self.send_header('Content-Range', f'bytes */{size}')
                        self.end_headers()
                        return
                self.send_response(206 if range_header else 200)
                self.send_header('Content-Type', {'.mp4': 'video/mp4', '.webp': 'image/webp', '.vtt': 'text/vtt; charset=utf-8'}[target.suffix])
                self.send_header('Content-Length', str(end - start + 1))
                self.send_header('Accept-Ranges', 'bytes')
                self.send_header('Cache-Control', 'no-store')
                if range_header:
                    self.send_header('Content-Range', f'bytes {start}-{end}/{size}')
                self.end_headers()
                if not head:
                    try:
                        with target.open('rb') as stream:
                            stream.seek(start)
                            remaining = end - start + 1
                            while remaining:
                                chunk = stream.read(min(65536, remaining))
                                if not chunk:
                                    break
                                self.wfile.write(chunk)
                                remaining -= len(chunk)
                    except (BrokenPipeError, ConnectionResetError):
                        pass
                return
            if head:
                super().do_HEAD()
            else:
                super().do_GET()

    server = ThreadingHTTPServer(('127.0.0.1', args.port), functools.partial(Handler, directory=str(ROOT / 'dist')))
    print(f'Local: http://127.0.0.1:{args.port} / private media: {available}', flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()

if __name__ == '__main__':
    main()
