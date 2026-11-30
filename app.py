from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import ssl, os
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if not isinstance(self.connection, ssl.SSLSocket):
            self.send_response(308); self.send_header('Location', 'https://localhost:19443/'); self.end_headers(); return
        body = b'Security hardening lab' if self.path == '/' else b'Not found'
        self.send_response(200 if self.path == '/' else 404)
        for k,v in {'Strict-Transport-Security':'max-age=31536000','Content-Security-Policy':"default-src 'none'; frame-ancestors 'none'; base-uri 'none'",'X-Content-Type-Options':'nosniff','X-Frame-Options':'DENY','Referrer-Policy':'no-referrer','Content-Type':'text/plain; charset=utf-8'}.items(): self.send_header(k,v)
        self.end_headers(); self.wfile.write(body) if self.command != "HEAD" else None
    do_HEAD = do_GET
if __name__ == '__main__':
    import threading
    http=ThreadingHTTPServer(('127.0.0.1',19080),Handler)
    threading.Thread(target=http.serve_forever,daemon=True).start()
    https=ThreadingHTTPServer(('127.0.0.1',19443),Handler)
    ctx=ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER);ctx.load_cert_chain(os.environ.get('CERT','cert.pem'),os.environ.get('KEY','key.pem'));https.socket=ctx.wrap_socket(https.socket,server_side=True);https.serve_forever()
