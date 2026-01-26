class sever_box:
    def __init__(self, html, type, file):
        self.html = html
        self.type = type
        self.file = file
        
    def server_path(self, handler, blank):
        if handler.path == self.html:
            handler.send_response(200)
            
            handler.send_header("content-type", f"{self.type}; charset=utf-8")
            handler.end_headers()
            
            if self.type != "text/html":
                
                with open(self.file, "rb") as f:
                    content = f.read()
                    
                    handler.wfile.write(content)
                
                with open(self.file, "r", encoding="utf-8") as f:
                    content = f.read()
            else:
                
                with open(self.file, "r") as f:
                    content = f.read()
                
                if self.file == "blank":
                    items_html = ""
                    
                    if blank:
                        for item in blank:
                            items_html = items_html + f'<div class="post_item">{item}</div>'
                    else:
                        items_html = ""
                    
                    real_content = content.replace("{items}", items_html)
                    handler.wfile.write(real_content.encode('utf-8'))
                
                elif self.file == "link": 
                    
                    links_html = ""
                    
                    for title in blank.keys():
                        from urllib.parse import quote
                        encoded_title = quote(title)
                        
                        links_html += f'<div class="link_item"><a href="/result.html?title={encoded_title}">{title}</a></div>\n'
                    
                    final_content = content.replace(
                        '<div id="id_link_box" class="link_box">', 
                        f'<div id="id_link_box" class="link_box">{links_html}'
                    )
                            
                    handler.wfile.write(final_content.encode("utf-8"))
                
                elif handler.path.startswith("/result.html?title="):
                    handler.send_response(200)
                    handler.send_header("Content-type", "text/html; charset=utf-8")
                    handler.end_headers()
                        
                    from urllib.parse import urlparse, parse_qs

                    parsed = urlparse(handler.path)
                    query = parse_qs(parsed.query)

                    title = query.get("title", [""])[0]
                    content = blank.get(title)
                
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
                    handler.wfile.write(new_page.encode("utf-8"))

    