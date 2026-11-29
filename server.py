# design/156 gate fixture: answers after ?delay=<seconds>, reports the build marker.
import http.server, os, time, urllib.parse
MARK = open('/app/marker.txt').read().strip()
class H(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        q = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
        d = float(q.get('delay', ['0'])[0])
        t0 = time.time()
        if d > 0:
            time.sleep(min(d, 290))
        body = f"marker={MARK} waited={time.time()-t0:.1f}s\n".encode()
        self.send_response(200)
        self.send_header('Content-Type', 'text/plain')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)
    def log_message(self, *a):
        pass
http.server.ThreadingHTTPServer(('0.0.0.0', 8080), H).serve_forever()
