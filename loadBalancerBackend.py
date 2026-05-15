from http.server import BaseHTTPRequestHandler, HTTPServer
import sys

PORT = int(sys.argv[1])

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content Type", "text/plain")
        self.end_headers()
        self.wfile.write(f"Response from server on port {PORT}".encode())

server = HTTPServer(("localhost", PORT), Handler)
print(f"Backend server running on port {PORT}")
server.serve_forever()



