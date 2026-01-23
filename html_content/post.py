# import server as sv
# <div class = "board">
#         <label class="board_title">자신의 생각을 입력하세요</label>

#         <div class ="input">
#             <input type="text" class = input_board>
#             <button class="input_btn">게시</button>
#         </div>    
#         </div>
        
        
post =""" 
        <div class=de_content>
            <div class = "board" id="board_loca">
                <label class="board_title">자신의 생각을 입력하세요</label>
                
                
                <div class="item_space">
                    {items} # dl
                </div>
                
                
                <form action="/" method="POST" class="input">
                    <input type="text" name="board_type" class = "input_board">
                    <button class="input_btn">게시</button>
                </form>
            </div>
        </div>
        """

