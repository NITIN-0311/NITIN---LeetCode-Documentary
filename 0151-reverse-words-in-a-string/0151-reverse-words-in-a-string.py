class Solution:
    def reverseWords(self, s: str) -> str:        
        s = s.strip()
        left , right = len(s)-1, len(s)-1
        reveresed_words = ''
        while right >= 0:

            while right >= 0 and (not s[right].isspace() or (right == 0 and s[right].isalnum())) :
                right -= 1
            
            left = right + 1

            while left < len(s) and s[left].isalnum():
                reveresed_words += s[left]
                left += 1
            
            reveresed_words +=  ' '

            while right >= 0 and s[right].isspace():
                right -= 1
        
        return reveresed_words.rstrip()


            