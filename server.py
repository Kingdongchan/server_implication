from http.server import HTTPServer, BaseHTTPRequestHandler
import path.path as path  
class server_maker(BaseHTTPRequestHandler):
    def do_GET(self):
        group = [
            path.sever_box("/result.html", "text/html", "result.html"),
            path.sever_box("/style.css", "text/css", "style.css")          
        ]
        
        for i in group:
            i.server_path(self)
            
            
        
        
server = HTTPServer(("",8000), server_maker)

print("http://localhost:8000/result.html")

try:
    server.serve_forever()
except:
    pass