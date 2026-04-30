#!/usr/bin/env python3
"""Local dev server with COOP/COEP headers required by FFmpeg.wasm (SharedArrayBuffer)."""
import http.server
import sys

PORT = 8080

class CORPHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cross-Origin-Opener-Policy", "same-origin")
        self.send_header("Cross-Origin-Embedder-Policy", "require-corp")
        super().end_headers()

    def log_message(self, format, *args):
        print(f"  {self.address_string()} - {format % args}")

if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else PORT
    with http.server.HTTPServer(("", port), CORPHandler) as httpd:
        print(f"\n  Gify server running at http://localhost:{port}\n")
        httpd.serve_forever()
