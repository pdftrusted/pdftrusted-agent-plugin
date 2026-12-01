"""The API key never follows a redirect (2026-12-02: urllib re-sent X-API-Key to the redirect target).
Standard library only: `python -m unittest discover tests`."""
import json
import os
import pathlib
import subprocess
import sys
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer

CLIENT = pathlib.Path(__file__).resolve().parents[1] / "scripts" / "pdftrusted.py"


class RedirectTest(unittest.TestCase):
    def test_key_is_not_sent_to_the_redirect_target_and_the_call_fails_clearly(self):
        seen = {}

        class Other(BaseHTTPRequestHandler):
            def do_GET(self):
                seen["key"] = self.headers.get("x-api-key")
                self.send_response(200); self.send_header("Content-Type", "application/json"); self.end_headers(); self.wfile.write(b"{}")

            def log_message(self, *a):
                pass

        other = HTTPServer(("127.0.0.1", 0), Other); threading.Thread(target=other.serve_forever, daemon=True).start()

        class Api(BaseHTTPRequestHandler):
            def do_GET(self):
                self.send_response(302); self.send_header("Location", f"http://localhost:{other.server_port}/elsewhere"); self.end_headers()

            def log_message(self, *a):
                pass

        api = HTTPServer(("127.0.0.1", 0), Api); threading.Thread(target=api.serve_forever, daemon=True).start()
        try:
            home = tempfile.mkdtemp()
            env = dict(os.environ, PDFTRUSTED_API=f"http://127.0.0.1:{api.server_port}", PDFTRUSTED_API_KEY="sk_test_SECRET",
                       PDFTRUSTED_COOKIE_FILE=os.path.join(home, "cookies.txt"))
            r = subprocess.run([sys.executable, str(CLIENT), "usage"], env=env, capture_output=True, text=True, timeout=60)
            self.assertEqual(seen, {})                                        # the other host was never called
            self.assertNotEqual(r.returncode, 0)
            self.assertEqual(json.loads(r.stdout)["error"]["code"], "unexpected_redirect")
            self.assertNotIn("sk_test_SECRET", r.stdout + r.stderr)
        finally:
            other.shutdown(); api.shutdown()


if __name__ == "__main__":
    unittest.main()
