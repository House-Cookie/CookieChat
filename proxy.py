#!/usr/bin/env python3
"""
CORS proxy for CookieChat (standard library only, nothing to install).

You do not need to tell it where to go: CookieChat sends the real URL of your API (the one
you already set in Customize > AI settings) in the X-Target header. The proxy forwards the
request and adds the CORS headers the browser requires.

Usage:
    python proxy.py            (port 8787)
    python proxy.py 9000       (another port; then change URL_PROXY_LOCAL in the page)

Then, in CookieChat > Customize > AI settings, turn on "Use local proxy".
Keep this window open while you use the chat. To stop it: Ctrl+C.

Security: it only listens on your own computer (127.0.0.1) and only accepts requests
coming from the page opened as a file or from localhost.
"""
import sys
import urllib.request
import urllib.error
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PORT = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 8787

SKIP_REQUEST = {"host", "origin", "referer", "content-length", "connection", "accept-encoding", "x-target", "x-destino"}
SKIP_RESPONSE = {"transfer-encoding", "connection", "content-encoding", "content-length",
                    "access-control-allow-origin", "access-control-allow-headers", "access-control-allow-methods"}


def origin_allowed(origin):
    # "null" = page opened as a file (file://). localhost / 127.0.0.1 are also allowed.
    if not origin or origin == "null":
        return True
    return origin.startswith(("http://localhost", "http://127.0.0.1", "https://localhost", "https://127.0.0.1"))


class Proxy(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def _cors(self):
        self.send_header("Access-Control-Allow-Origin", self.headers.get("Origin") or "*")
        self.send_header("Vary", "Origin")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, PUT, DELETE, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", self.headers.get("Access-Control-Request-Headers") or "*")
        self.send_header("Access-Control-Max-Age", "86400")

    def _error(self, code, message):
        data = ('{"error":{"message":"Proxy: %s"}}' % message.replace('"', "'")).encode()
        self.send_response(code)
        self._cors()
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_OPTIONS(self):
        if not origin_allowed(self.headers.get("Origin")):
            return self._error(403, "origin not allowed")
        self.send_response(204)
        self._cors()
        self.send_header("Content-Length", "0")
        self.end_headers()

    def _forward(self):
        length = int(self.headers.get("Content-Length") or 0)
        body = self.rfile.read(length) if length else None
        if not origin_allowed(self.headers.get("Origin")):
            return self._error(403, "origin not allowed")
        target = (self.headers.get("X-Target") or self.headers.get("X-Destino") or "").strip()
        if not target.startswith(("http://", "https://")):
            return self._error(400, "missing X-Target header with the API URL")
        headers_out = {k: v for k, v in self.headers.items() if k.lower() not in SKIP_REQUEST}
        headers_out["User-Agent"] = "CookieChat-proxy"
        req = urllib.request.Request(target, data=body, headers=headers_out, method=self.command)
        try:
            r = urllib.request.urlopen(req, timeout=300)
        except urllib.error.HTTPError as e:      # API errors (401, 404...) are returned as they are
            r = e
        except Exception as e:                   # could not even connect
            return self._error(502, str(e))
        data = r.read()
        self.send_response(getattr(r, "status", None) or r.code)
        for k, v in r.headers.items():
            if k.lower() not in SKIP_RESPONSE:
                self.send_header(k, v)
        self._cors()
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    do_GET = do_POST = do_PUT = do_DELETE = _forward

    def log_message(self, fmt, *args):
        target = (self.headers.get("X-Target") or self.headers.get("X-Destino") or "")[:80]
        sys.stderr.write("  %s %s -> %s\n" % (self.command, target, args[1] if len(args) > 1 else ""))


if __name__ == "__main__":
    print("CookieChat CORS proxy ready at http://localhost:%d" % PORT)
    print("In CookieChat, turn on 'Use local proxy'. Keep this window open (Ctrl+C to stop).")
    ThreadingHTTPServer(("127.0.0.1", PORT), Proxy).serve_forever()
