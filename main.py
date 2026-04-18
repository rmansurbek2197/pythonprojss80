from http.server import BaseHTTPRequestHandler, HTTPServer
import os
import mimetypes

class RequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        file_path = '.' + self.path
        if os.path.isfile(file_path):
            self.send_response(200)
            mime_type, _ = mimetypes.guess_type(file_path)
            self.send_header('Content-type', mime_type)
            self.end_headers()
            with open(file_path, 'rb') as file:
                self.wfile.write(file.read())
        else:
            self.send_response(404)
            self.send_header('Content-type', 'text/plain')
            self.end_headers()
            self.wfile.write(b'File not found')

def run_server():
    server_address = ('', 8000)
    httpd = HTTPServer(server_address, RequestHandler)
    print('Server is running on port 8000...')
    httpd.serve_forever()

run_server()