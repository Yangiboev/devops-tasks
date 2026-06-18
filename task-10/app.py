from http.server import BaseHTTPRequestHandler, HTTPServer


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"ok")
        else:
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"Hello from DevOps lab v2\n")


if __name__ == "__main__":
    print("Serving on http://0.0.0.0:8080  (Ctrl+C to stop)")
    HTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
