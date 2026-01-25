class post_server_box:
    def __init__(self, blank, content_type, location):
        self.blank = blank
        self.content_type = content_type
        self.location = location
        
    def post_sever_pash(self, handler, data):
        
        from urllib.parse import unquote
        value = data.split('=')[1]
        
        real_data = unquote(value)
        
        real_data = unquote(value).replace('+', ' ')
        
        self.blank.append(real_data)
        
        handler.send_response(303)
        handler.send_header(f"{self.content_type}", f"{self.location}")
        handler.end_headers()
    
    def post_server_link(self, handelr, data):
       
        from urllib.parse import parse_qs
        real_data = parse_qs(data)
        
        title = real_data.get("title",[" "])[0]
        content = real_data.get("content", [" "])[0]
        
        self.blank[title] = content
        
        handelr.send_response(303) 
        handelr.send_header(f"{self.content_type}", f"{self.location}")
        handelr.end_headers()
            