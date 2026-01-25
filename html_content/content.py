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

