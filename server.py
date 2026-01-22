from http.server import HTTPServer, BaseHTTPRequestHandler
import path.path as path  

blank = []

class server_maker(BaseHTTPRequestHandler):
    def do_GET(self):
        group = [
            path.sever_box("/result.html", "text/html", "result.html"),
            path.sever_box("/style.css", "text/css", "style.css")          
        ]
        
        for i in group:
            i.server_path(self, blank)
    
    def do_POST(self):
        content_length = int(self.headers.get("Content-Length", 0))
        
        raw_data = self.rfile.read(content_length).decode('utf-8')
        
        from urllib.parse import unquote
        value = raw_data.split('=')[1]
        real_data = unquote(value)
        
        real_data = unquote(value).replace('+', ' ')
        
        blank.append(real_data)
        
        self.send_response(303)
        self.send_header("Location", "/result.html#board_loca")
        self.end_headers()
        
server = HTTPServer(("",8000), server_maker)

print("http://localhost:8000/result.html")
## id가 경로가 되는구나....
try:
    server.serve_forever()
except:
    pass