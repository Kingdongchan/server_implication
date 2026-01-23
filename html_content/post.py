blank = []

class post:
    def __init__(self, div_class, div_id, label_class, item_class):
        self.div_class = div_class
        self.div_id = div_id
        self.label_class = label_class
        self.item_class = item_class
    
    def post_mk(self):
        board_post = f"""
        <div class = {self.div_class} id={self.div_id}>
                <label class={self.label_class}>방명록</label>
                
                
                <div class={self.item_class}>
                    {{items}} 
                </div>
                
                
                <form action="/" method="POST" class="input">
                    <input type="text" name="board_type" class = "input_board">
                    <button class="input_btn">게시</button>
                </form>
            </div>        
        """
        blank.append(board_post)

result = post("de_content", "board_loca", "input_btn", "item_space")
result.post_mk()

result_post = "".join(blank)

# import server as sv
# <div class = "board">
#         <label class="board_title">자신의 생각을 입력하세요</label>

#         <div class ="input">
#             <input type="text" class = input_board>
#             <button class="input_btn">게시</button>
#         </div>    
#         </div>
        
        
# post =""" 
#         <div class=de_content>
#             <div class = "board" id="board_loca">
#                 <label class="board_title">방명록</label>
                
                
#                 <div class="item_space">
#                     {items} # dl
#                 </div>
                
                
#                 <form action="/" method="POST" class="input">
#                     <input type="text" name="board_type" class = "input_board">
#                     <button class="input_btn">게시</button>
#                 </form>
#             </div>
#         </div>
#         """