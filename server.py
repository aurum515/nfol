from http.server import HTTPServer, BaseHTTPRequestHandler
import json

class SimpleHTTPRequestHandler(BaseHTTPRequestHandler):
    def do_POST(self):
        content_length = int(self.headers['Content-Length'])
        post_data = self.rfile.read(content_length)
        
        print("\n--- ПОЛУЧЕНЫ ДАННЫЕ ОТ БОТА ---")
        
        data = json.loads(post_data.decode('utf-8'))
        print(json.dumps(data, indent=4, ensure_ascii=False))
        print("--------------------------------\n")
        
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.end_headers()
        self.wfile.write(b'{"status": "success"}')

server = HTTPServer(('localhost', 8080), SimpleHTTPRequestHandler)
print("Тестовый сервер запущен на http://localhost:8080...")
server.serve_forever()