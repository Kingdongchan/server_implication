from http.server import HTTPServer, BaseHTTPRequestHandler
import path.path as path  
class server_maker(BaseHTTPRequestHandler):
    def do_GET(self):
        main_server =path.sever_box("/result.html", "text/html", "result.html")
        main_server.server_path()
        
server = HTTPServer(("",8000), server_maker)

print("http://localhost:8000/result.html")

try:
    server.serve_forever()
except:
    pass