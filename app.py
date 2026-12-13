from http.server import BaseHTTPRequestHandler, HTTPServer

def add(a, b):
    return a + b

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Hello from my CI/CD pipeline!")

if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8000), Handler).serve_forever()
