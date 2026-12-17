import http.server
import os
import socketserver

PORT_MAIN = 8000
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

class CustomHTTPHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=BASE_DIR, **kwargs)

    def end_headers(self):
        # Enable CORS and avoid aggressive caching in local dev
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Cache-Control', 'no-cache, no-store, must-revalidate')
        super().end_headers()

    def do_GET(self):
        # Handle trailing slash redirect for directories
        clean_path = self.path.split('?')[0].split('#')[0]
        full_path = os.path.join(BASE_DIR, clean_path.lstrip('/'))
        if os.path.isdir(full_path) and not self.path.split('?')[0].endswith('/'):
            query = ('?' + self.path.split('?')[1]) if '?' in self.path else ''
            self.send_response(301)
            self.send_header('Location', clean_path + '/' + query)
            self.end_headers()
            return
        super().do_GET()

def main():
    print("=" * 60)
    print("  AuraToolKit 360 - Local Development Server")
    print("=" * 60)

    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("", PORT_MAIN), CustomHTTPHandler) as httpd:
        print(f"[OK] Main AuraToolkit360 website is live on http://localhost:{PORT_MAIN}")
        print("=" * 60)
        print(f"  - Home Page:          http://localhost:{PORT_MAIN}/")
        print(f"  - Converter Suite:    http://localhost:{PORT_MAIN}/converter/")
        print(f"  - Resume Builder:     http://localhost:{PORT_MAIN}/resume-cv-maker/")
        print(f"  - Cover Letter Maker: http://localhost:{PORT_MAIN}/cover-letter-maker/")
        print(f"  - ATS Score Checker:  http://localhost:{PORT_MAIN}/resume-score-checker/")
        print(f"  - HR Bulk Screener:   http://localhost:{PORT_MAIN}/hr-helper/")
        print(f"  - Blogs & Guides:     http://localhost:{PORT_MAIN}/blogs/")
        print("=" * 60)
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nShutting down server.")

if __name__ == '__main__':
    main()
