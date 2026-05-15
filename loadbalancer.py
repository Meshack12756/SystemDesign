from http.server import BaseHTTPRequestHandler, HTTPServer
import requests

# List of backend servers
servers = [
    "http://localhost:8001",
    "http://localhost:8002",
    "http://localhost:8003"
]

current = 0  # keeps track of which server to use

class LoadBalancerHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        global current
        
        # Pick server using round-robin
        server = servers[current]
        current = (current + 1) % len(servers)

        try:
            # Forward request to backend
            response = requests.get(server)

            # Send response back to client
            self.send_response(response.status_code)
            self.send_header("Content-type", "text/plain")
            self.end_headers()
            self.wfile.write(response.content)

        except Exception as e:
            self.send_response(500)
            self.end_headers()
            self.wfile.write(f"Error: {str(e)}".encode())

server = HTTPServer(("localhost", 8080), LoadBalancerHandler)
print("Load balancer running on port 8080")
server.serve_forever()
