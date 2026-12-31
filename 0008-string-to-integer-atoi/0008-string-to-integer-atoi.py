class Solution:

    def myAtoi(self, s: str) -> int:
        res = 0
        neg = False

        right = 0        
        while right < len(s) and s[right] == ' ':
            right += 1

        if right < len(s):
            if s[right] == '-':
                right += 1
                neg = True
            elif s[right] == '+':
                right += 1

        while right < len(s) and 47 < ord(s[right]) < 58:
                n = ord(s[right]) - 48
                res = (res * 10) + n
                right += 1

        base = pow(2,31)
        if neg:                      
            if -res < -base:
                return -base                
            return -res

        if res > base-1:   
            return base -1
        return res