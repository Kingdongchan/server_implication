import html_content.content as con
import html_content.post as pst
import html_content.link_post as lpst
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
final_html = temp.replace("{{TITLE_CONTENT}}", html_content).replace("{{CONTENT}}", type).replace("{{POST}}", pst.result_post)\
    .replace("{{LINKPOST}}", lpst.a)
    

with open("result.html", "w", encoding="utf-8") as f:
    f.write(final_html)

