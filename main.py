import html_content.content as con
import html_content.post as pst

blank = []

type = con.html_content_blank


class desire:
    def __init__(self, id_div, class_div, href_desire, content):
        self.id_div = id_div
        self.class_div = class_div
        self.href_desire = href_desire
        self.content = content
        
    def triangle_title(self):
        title = f"""
        <div id={self.id_div} class={self.class_div}>
            <a href ={self.href_desire}>
                <h1>{self.content}</h1>
            </a>
        </div>
        """
        
        blank.append(title)

word ={"first" : desire("first", "desire", "#first_title", "자아 <br>실현 욕구"),
    "second" : desire("second", "desire", "#second_title", "존경 욕구"),
    "third" : desire("thrid", "desire", "#third_title", "소속감와 애정욕구"),
    "fourth" : desire("fourth", "desire", "#fourth_title", "안전 욕구"),
    "fifth" : desire("fifth", "desire", "#fifth_title", "생리적 욕구")}

keys = list(word.keys())

for i in range(len(keys)):
    key_name = keys[i]
    taget_obj = word[key_name]
    taget_obj.triangle_title()
        

html_content = "".join(blank)

with open("index.html", "r", encoding="utf-8") as f:
    temp = f.read()
final_html = temp.replace("{{TITLE_CONTENT}}", html_content).replace("{{CONTENT}}", type).replace("{{POST}}", pst.result_post)
    

with open("result.html", "w", encoding="utf-8") as f:
    f.write(final_html)




#  <div id="first" class="desire">
#     <a href ="#first_content">
#         <h1>자아<br>실현 욕구</h1>
#     </a>
# </div>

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
    
# first.triangle_title()
# second.triangle_title()
# third.triangle_title()
# fourth.triangle_title()
# fifth.triangle_title()