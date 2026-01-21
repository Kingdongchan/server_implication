class sever_box:
    def __init__(self, html, content_type, type, file):
        self.html = html
        self.content_type = content_type
        self.type = type
        self.file = file
        
    def server_path(self):
        if self.path == self.html:
            self.send_response(200)
            
            self.send_header(self.content_type, f"{self.type}; charset=utf-8")
            self.end_header
            
            with open(self.file) as f:
                content = f.read()
                self.wfile.write(content.encode("urt-8"))
        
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
    