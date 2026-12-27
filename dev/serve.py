"""Development server for the Bluehound theme.

Serves only jfin-bluehound.css and assets/, with the CORS header that browsers
require for cross-origin fonts, and with caching turned off.

    python dev/serve.py          # this PC only (http://localhost:8123)
    python dev/serve.py --lan    # also reachable by other devices, e.g. a phone
"""

import argparse
import functools
import http.server
import pathlib
import posixpath
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent


class Handler(http.server.SimpleHTTPRequestHandler):
    def send_head(self):
        path = urllib.parse.unquote(urllib.parse.urlsplit(self.path).path)
        path = posixpath.normpath(path.replace("\\", "/"))
        is_file = (ROOT / path.lstrip("/")).is_file()
        allowed = path == "/jfin-bluehound.css" or path.startswith("/assets/")
        if not (allowed and is_file):
            self.send_error(404)
            return None
        return super().send_head()

    def end_headers(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Cache-Control", "no-store")
        super().end_headers()


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--port", type=int, default=8123)
    parser.add_argument("--lan", action="store_true", help="listen on all interfaces")
    args = parser.parse_args()

    host = "0.0.0.0" if args.lan else "127.0.0.1"
    handler = functools.partial(Handler, directory=str(ROOT))
    with http.server.ThreadingHTTPServer((host, args.port), handler) as server:
        print(f"Serving on port {args.port} ({'LAN' if args.lan else 'this PC only'}). Ctrl+C stops.")
        address = "<this-PC's-LAN-IP>" if args.lan else "localhost"
        print(f'Custom CSS line:  @import url("http://{address}:{args.port}/jfin-bluehound.css");')
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
