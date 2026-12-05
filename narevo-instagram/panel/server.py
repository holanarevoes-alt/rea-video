import http.server, json, os, sqlite3, sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.path.join(BASE, "data", "narevo.db")
PANEL = os.path.join(BASE, "panel")

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=PANEL, **k)

    def do_GET(self):
        if self.path == "/api/data":
            conn = sqlite3.connect(DB)
            conn.row_factory = sqlite3.Row
            pieces = [dict(r) for r in conn.execute("SELECT dia,angulo,gancho,palabra_clave,estado FROM content_pieces ORDER BY dia")]
            problems = [dict(r) for r in conn.execute("SELECT frase,fuente,frecuencia,encaje FROM problems ORDER BY frecuencia DESC LIMIT 15")]
            conn.close()
            alerts = []
            if not pieces:
                alerts.append("Sin piezas: ejecuta 'python narevo.py seed'.")
            data = {"pieces": pieces, "problems": problems, "alerts": alerts}
            body = json.dumps(data, ensure_ascii=False).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        super().do_GET()

def run(port=8000):
    httpd = http.server.HTTPServer(("0.0.0.0", port), Handler)
    print(f"Panel en http://localhost:{port}")
    httpd.serve_forever()

if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
    run(port)
