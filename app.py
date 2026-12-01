from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from pathlib import Path

from courier_planner import load_dataset, plan_delivery

PORT = 8000
BASE_DIR = Path(__file__).parent


class CourierHandler(BaseHTTPRequestHandler):
    def _send_json(self, payload: dict, status: int = 200) -> None:
        data = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self) -> None:
        if self.path in ("/", "/index.html"):
            html_path = BASE_DIR / "index.html"
            if not html_path.exists():
                self.send_error(404, "index.html not found")
                return
            content = html_path.read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(content)))
            self.end_headers()
            self.wfile.write(content)
            return

        if self.path.startswith("/api/dataset/"):
            name = self.path.split("/")[-1]
            if name not in {"small", "medium", "large"}:
                self._send_json({"error": "Invalid dataset name"}, 400)
                return
            ds_path = BASE_DIR / "data" / f"{name}.json"
            if not ds_path.exists():
                self._send_json({"error": f"{name}.json not found. Run make_data.py first."}, 404)
                return
            self._send_json(load_dataset(ds_path))
            return

        self.send_error(404, "Not Found")

    def do_POST(self) -> None:
        if self.path == "/api/plan":
            length = int(self.headers.get("Content-Length", 0))
            body = json.loads(self.rfile.read(length).decode("utf-8"))
            dataset = body.get("dataset")
            sort_by = body.get("sort_by", "ratio")
            return_to_depot = bool(body.get("return_to_depot", True))

            try:
                result = plan_delivery(
                    dataset,
                    sort_by=sort_by,
                    return_to_depot=return_to_depot,
                )
                self._send_json(result)
            except Exception as exc:
                self._send_json({"error": str(exc)}, 400)
            return

        self.send_error(404, "Not Found")


if __name__ == "__main__":
    server = HTTPServer(("127.0.0.1", PORT), CourierHandler)
    print(f"Mini-Courier Planner UI running at http://127.0.0.1:{PORT}")
    print("Press Ctrl+C to stop.")
    server.serve_forever()