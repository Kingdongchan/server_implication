from http.server import HTTPServer, BaseHTTPRequestHandler
import path.path as path  
import path.post_path as pst_path
blank = []
# link_blank = []

class server_maker(BaseHTTPRequestHandler):
    def do_GET(self):
        group = [
            path.sever_box("/result.html", "text/html", "result.html"),
            path.sever_box("/style.css", "text/css", "style.css"),
        ]
        
        for i in group:
            i.server_path(self, blank)
    
    def do_POST(self):
        board = pst_path.post_server_box(blank, "Location", "/result.html#board_loca")
        board.post_sever_pash(self)
         
        #do_POST의 이유 
            # 보이지 않는 몸체
            #do_GET으로 만들 수는 있지만 중복생성이 되지 않음. 
            # 오류가 날 수 도 있음
            
server = HTTPServer(("",8000), server_maker)

print("http://localhost:8000/result.html")
## id가 경로가 되는구나....
try:
    server.serve_forever()
except:
    pass