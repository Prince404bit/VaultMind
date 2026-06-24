import http.server
import socketserver
import os

PORT = 3001
FRONTEND_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "frontend")

os.chdir(FRONTEND_DIR)

handler = http.server.SimpleHTTPRequestHandler

with socketserver.TCPServer(("", PORT), handler) as httpd:
    print(f"Frontend running at: http://localhost:{PORT}/chat_ui/index.html")
    print(f"Upload page:         http://localhost:{PORT}/upload_ui/upload.html")
    print(f"Sources page:        http://localhost:{PORT}/source_viewer/sources.html")
    print("Press CTRL+C to stop.")
    httpd.serve_forever()
