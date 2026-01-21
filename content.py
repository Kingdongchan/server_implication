# <div id="fifth_content">
#             <h1 id="fifth_title">1. 생리적 욕구</h1>
#             <p class="content"><br>
#             </p>
#         </div>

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

blank = []

def div_title(title):
    div_id = f"<div id={title}>"
    
    blank.append(div_id)
    
def h1_id(id, content):
    h1 = f"<h1 id={id}> {content}"
    
    blank.append(h1)
    
def p_classp(p_tag, content):
    p1 = f"<p class={p_tag}>{content}"
    
    blank.append(p1)
    
    