"""Minimal test app for bloonio_deploy e2e verification.

Contract: listens on $PORT (injected as 8080 by the platform).
"""
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PORT = int(os.environ["PORT"])


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        body = (
            "hello from bloonio-deploy-test-app V4 (full-cycle demo) | "
            f"greeting={os.environ.get('GREETING', 'none')} | "
            f"note={os.environ.get('NOTE', 'none')}\n"
        ).encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, fmt, *args):
        print(f"request: {fmt % args}", flush=True)


print(f"listening on 0.0.0.0:{PORT}", flush=True)
ThreadingHTTPServer(("0.0.0.0", PORT), Handler).serve_forever()
