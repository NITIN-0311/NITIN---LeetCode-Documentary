class Solution:
    def compress(self, chars: list[str]) -> int:
        s = ''
        left, right = 0 , 1
        count = 0
        while right < len(chars):
            if chars[left] == chars[right]:                
                count = right - left + 1                
            else:
                s =  s + chars[left] + (str(count) if count > 1 else "")
                left = right                
                count = 0 
            right += 1

        s =  s + chars[left] + (str(count) if count > 1 else "")

        for idx in range(len(s)):
            chars[idx] = s[idx]

        return len(s)
            

