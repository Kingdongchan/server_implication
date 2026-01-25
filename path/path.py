class sever_box:
    def __init__(self, html, type, file):
        self.html = html
        self.type = type
        self.file = file
        
    def server_path(self, handler, blank, link):
        if handler.path == self.html:
            handler.send_response(200)
            
            handler.send_header("content-type", f"{self.type}; charset=utf-8")
            handler.end_headers()
            
            if self.type != "text/html":
                
                with open(self.file, "rb") as f:
                    content = f.read()
                    
                    handler.wfile.write(content)
            else:
                
                with open(self.file, "r", encoding="utf-8") as f:
                    content = f.read()
                
                items_html = ""
                
                if blank:
                    for item in blank:
                        items_html = items_html + f'<div class="post_item">{item}</div>'
                else:
                    items_html = ""
                
                real_content = content.replace("{items}", items_html)
                handler.wfile.write(real_content.encode('utf-8'))
            
                links_html = ""
                
                for title in link.keys():
                    from urllib.parse import quote
                    encoded_title = quote(title)
                    
                    links_html += f'<div class="link_item"><a href="/result.html?title={encoded_title}">{title}</a></div>\n'
                
                final_content = content.replace(
                    '<div id="id_link_box" class="link_box">', 
                    f'<div id="id_link_box" class="link_box">{links_html}'
                )
                        
                self.wfile.write(final_content.encode("utf-8"))
                