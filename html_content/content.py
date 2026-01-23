import html_content.theory_content as tc
desire_blank = []

class desire_content:
    def __init__(self, div_id, div_class, h1_id, h1_content, p_tag, p_content):
        self.div_id = div_id
        self.div_class = div_class
        self.h1_id = h1_id
        self.h1_content = h1_content
        self.p_tag = p_tag
        self.p_content = p_content
        
    def dseire_content_maker(self):
        desire = f"""
        <div id ={self.div_id} class={self.div_class}>

            <h1 id={self.h1_id}>{self.h1_content}</h1>
                <p class={self.p_tag}>{self.p_content}</p>
        </div>
        """
        
        desire_blank.append(desire)

word = {
    "first": desire_content("de_first_content", "de_content", "fifth_title", "1. 생리적욕구", "content", tc.first_content),
    "second" : desire_content("de_second_content", "de_content", "fourth_title", "2. 안전 욕구", "content", tc.second_content),
    "third" : desire_content("de_third_content", "de_content", "third_title", "3. 소속감와 애정 욕구", "content", tc.third_content),
    "fourth" : desire_content("de_fourth_content", "de_content", "second_title", "4. 존경 욕구", "content", tc.fourth_content),
    "fifth" : desire_content("de_fifth_content", "de_content", "first_title", "5. 자아실현 욕구", "content", tc.fifth_content)
    }

keys = list(word.keys())

for i in range(len(keys)):
    key_name = keys[i]
    taget_obj = word[key_name]
    taget_obj.dseire_content_maker()


html_content_blank = "".join(desire_blank)




# <div id="fifth_content">
#             <h1 id="fifth_title">1. 생리적 욕구</h1>
#             <p class="content"><br>
#             </p>
#         </div>
\
#         <div id="fourth_content">
#             <h1 id="fourth_title">2. 안전 욕구</h1>
#             <p class="content"><br>
#             </p>
#         </div>
        
#         <div id="third_content">
#             <h1 id="third_title">3. 소속감와 애정 욕구</h1>
#             <p class="content"><br>
#             </p>
#         </div>

#                 <div id="second_content">
#             <h1 id="third_title" >4. 존경 욕구</h1>
#             <p class="content"><br>
#             </p>
#         </div>
#                 <div id="first_content">
#             <h1 id="third_title">5. 자아실현 욕구</h1>
#             <p class="content"><br>
#             </p>
#         </div>

# blank = []

# def div_title(title):
#     div_id = f"<div id={title}>"
    
#     blank.append(div_id)
    
# def h1_id(id, content):
#     h1 = f"<h1 id={id}> {content}"
    
#     blank.append(h1)
    
# def p_classp(p_tag, content):
#     p1 = f"<p class={p_tag}>{content}"
    

#     blank.append(p1)
# with open("index.html", "r", encoding="utf-8") as f:
#     temp = f.read()
    
# final_html = temp.replace("{{CONTENT}}", html_content)

# with open("result.html", "w", encoding="utf-8") as f:
#     f.write(final_html)
    

# first.dseire_content_maker()
# second.dseire_content_maker()
# third.dseire_content_maker()
# fourth.dseire_content_maker()
# fifth.dseire_content_maker()
