#  <div id="first" class="desire">
#     <a href ="#first_content">
#         <h1>자아<br>실현 욕구</h1>
#     </a>
# </div>

blank = []


def div_desire(id_div, class_div):
    div = f"<div id={id_div} class={class_div}> "
    
    blank.append(div)
    
def href_desire(href_desire):
    href= f"< href = {href_desire}>"
    
    blank.append(href)
        
def content_desire(content):
    h1= f"<h1>{content}<h1>"
    
    blank.append(h1)
    
def column ():
    col = "\n"
    
    blank.append(col)