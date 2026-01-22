class sever_box:
    def __init__(self, html, type, file):
        self.html = html
        self.type = type
        self.file = file
        
    def server_path(self, handler):
        if handler.path == self.html:
            handler.send_response(200)
            
            handler.send_header("content-type", f"{self.type}; charset=utf-8")
            handler.end_headers()
            
            with open(self.file, "rb") as f:
                content = f.read()
                
                handler.wfile.write(content)

# if self.path == "/result.html":                
#     self.send_response(200)
#     self.send_header("content-type", "text/html; charset=utf-8")
#     self.end_headers()
#     with open("theory.html") as t:
#         content = t.read() 
#         self.wfile.write(content.encode("utf-8"))
# elif self.path == "/style.css":
#     self.send_response(200)
#      self.send_header("content-type", "text/css; charset=utf-8")
#     self.end_headers()
#     with open("style.css") as t:
#         content = t.read() 
#         self.wfile.write(content.encode("utf-8"))


# def server_path (html):
#     if self.path == html:

# def server_responce (num):
#     self.send_reponse(num)
    
# def content_type(content_type, type):
#     self.send_header(content_type, type)
#     self.end_header
    