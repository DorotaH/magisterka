class Solution:
    def  reverseWords(self, s: str) -> str:
        curr_word = ""
        ans = []
        
        for  char in  s:
            if not char == ' ':
                curr_word += char
            else:
                if curr_word != "":   # if it is a newly separately word
                    ans.append(curr_word)
                    curr_word = ""
        
        if  curr_word != "":
            ans.append(curr_word)
        
        return  " ".join(ans[::-1])
