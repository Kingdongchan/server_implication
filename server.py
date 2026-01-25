from http.server import HTTPServer, BaseHTTPRequestHandler
import path.path as path  
import path.post_path as pst_path
blank = []
link = {}

class server_maker(BaseHTTPRequestHandler):
    def do_GET(self):
        group = [
            path.sever_box("/result.html", "text/html", "result.html"),
            path.sever_box("/style.css", "text/css", "style.css"),
        ]
        
        for i in group:
            i.server_path(self, blank, link)
        
        if self.path.startswith("/result.html?title="):
            from urllib.parse import urlparse, parse_qs

            parsed = urlparse(self.path)
            query = parse_qs(parsed.query)

            title = query.get("title", [""])[0]
            content = link.get(title)
            
            self.send_response(200)
            self.send_header("content-type", "text/html; charset=utf-8")
            self.end_headers()
            
            new_page = f"""
            <!DOCTYPE html>
            <html>
                <head><meta charset="utf-8"></head>
                <body>
                    <h1>제목: {title}</h1>
                    <br>
                    <p>내용: {content}</p>
                </body>
            </html>
            """
            self.wfile.write(new_page.encode("utf-8"))
    
    def do_POST(self):
        
        content_length = int(self.headers.get("Content-Length", 0))
        data = self.rfile.read(content_length).decode("utf-8")
        
        if "title=" in data:
            link_board = pst_path.post_server_box(link, "Location", "/result.html")
            link_board.post_server_link(self, data)
        else:    
            board = pst_path.post_server_box(blank, "Location", "/result.html#board_loca")
            board.post_sever_pash(self, data)
        
        
server = HTTPServer(("",8000), server_maker) 

print("http://localhost:8000/result.html")
## id가 경로가 되는구나....
try:
    server.serve_forever()
except: 
    pass
