class Solution:

    def myAtoi(self, s: str) -> int:
        res = 0
        sign = 1
        right = 0  
        
        while right < len(s) and s[right] == ' ':
            right += 1

        if right < len(s):
            if s[right] == '-':
                right += 1
                sign = -1
                
            elif s[right] == '+':
                right += 1

        while right < len(s) and 47 < ord(s[right]) < 58:
                n = ord(s[right]) - 48
                res = (res * 10) + n
                right += 1

        base = pow(2,31)
        res = sign * res                      

        if res < -base:
            return -base                
            
        if res > base-1:   
            return base -1
            
        return res