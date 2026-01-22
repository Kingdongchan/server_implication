# import server as sv
# <div class = "board">
#         <label class="board_title">자신의 생각을 입력하세요</label>

#         <div class ="input">
#             <input type="text" class = input_board>
#             <button class="input_btn">게시</button>
#         </div>    
#         </div>
        
        
post =""" 
        <div class = "board">
            <label class="board_title">자신의 생각을 입력하세요</label>
            <div>
            
            <div class ="input">
            <form action="localhost:8000" method="POST" class="input">
                <input type="text" class = input_board>
                <button class="input_btn">게시</button>
            </form>
            </div>    
        </div>
        """
