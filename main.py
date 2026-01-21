import content as con

#  <div id="first" class="desire">
#     <a href ="#first_content">
#         <h1>자아<br>실현 욕구</h1>
#     </a>
# </div>

blank = []
type = con.html_desire_blank

# def div_desire(id_div, class_div):
#     div = f"<div id={id_div} class={class_div}> "
    
#     blank.append(div)
    
# def href_desire(href_desire):
#     href= f"< href = {href_desire}>"
    
#     blank.append(href)
        
# def content_desire(content):
#     h1= f"<h1>{content}<h1>"
    
#     blank.append(h1)
    
# def column ():
#     col = "\n"
    
#     blank.append(col)


class desire:
    def __init__(self, id_div, class_div, href_desire, content):
        self.id_div = id_div
        self.class_div = class_div
        self.href_desire = href_desire
        self.content = content
        
    def triangle_title(self):
        title = f"""
        <div id={self.id_div} class={self.class_div}>
            <a href {self.href_desire}>
                <h1>{self.content}</h1>
            </a>
        </div>
        """
        
        blank.append(title)
        
        
a = desire("first", "desire", "#first_content", "자아 \n 실현 욕구")
a.triangle_title()

html_content = "".join(blank)

with open("index.html", "r", encoding="utf-8") as f:
    temp = f.read()
    
final_html = temp.replace("{{TITLE_CONTENT}}", html_content).replace("{{CONTENT}}", type)

with open("result.html", "w", encoding="utf-8") as f:
    f.write(final_html)