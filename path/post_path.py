class post_server_box:
    def __init__(self, blank, content_type, location):
        self.blank = blank
        self.content_type = content_type
        self.location = location
        
    def post_sever_pash(self, handler):
        content_length = int(handler.headers.get("Content-Length", 0))
        
        raw_data = handler.rfile.read(content_length).decode('utf-8')
        
        from urllib.parse import unquote
        value = raw_data.split('=')[1]
        
        real_data = unquote(value)
        
        real_data = unquote(value).replace('+', ' ')
        
        self.blank.append(real_data)
        
        handler.send_response(303)
        handler.send_header(f"{self.content_type}", f"{self.location}")
        handler.end_headers()
        
        
# content_length = int(self.headers.get("Content-Length", 0))
        
#         raw_data = self.rfile.read(content_length).decode('utf-8')
        
#         from urllib.parse import unquote
#         value = raw_data.split('=')[1]
#         real_data = unquote(value)
        
#         real_data = unquote(value).replace('+', ' ')
        
#         blank.append(real_data)
        
#         self.send_response(303)
#         self.send_header("Location", "/result.html#board_loca")
#         self.end_headers()
        