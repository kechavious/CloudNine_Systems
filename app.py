"""Serve the read-only CloudNine dashboard from the SQLite project export."""
import argparse
from contextlib import closing
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlsplit

from scripts.build_milestone2 import (
    ATLAS, EXPORT, FOCAL_SHARES, FOCAL_USAGE, connection, queries, query_all,
    render_dashboard,
)


def dashboard():
    with closing(connection()) as db:
        db.executescript(EXPORT.read_text(encoding="utf-8"))
        results = query_all(db, queries())
        usage = db.execute(FOCAL_USAGE, (ATLAS,)).fetchone()
        shares = db.execute(FOCAL_SHARES, (usage["charge_id"],)).fetchall()
    return (
        render_dashboard(results, usage, shares)
        .replace("Group 4 Wireframe", "Group 4 Dashboard")
        .replace("Milestone 2 wireframe · Recorded query results from the synthetic database",
                 "Final project · SQLite query results · Synthetic data")
    )


class DashboardHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if urlsplit(self.path).path != "/":
            self.send_error(404)
            return
        page = dashboard().encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(page)))
        self.end_headers()
        self.wfile.write(page)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()
    with HTTPServer((args.host, args.port), DashboardHandler) as server:
        print(f"CloudNine dashboard at http://{args.host}:{args.port}", flush=True)
        server.serve_forever()
