class Solution:

    def myAtoi(self, s: str) -> int:
        res = 0
        neg = False
        def isDigit(char):
            return 47 < ord(char) < 58

        right = 0        
        while right < len(s) and s[right] == ' ':
            right += 1

        if right < len(s) and s[right] == '-':
            right += 1
            neg = True
        elif right < len(s) and s[right] == '+':
            right += 1

        while right < len(s) and isDigit(s[right]):
                n = ord(s[right]) - 48
                res = (res * 10) + n
                right += 1
        print(res)
        if neg:            
            if -res < -(2 ** 31):
                return -(2 ** 31)
                
            return -res

        if res > ((2 ** 31)-1):   
            print('ret') 
            return (2 ** 31) -1

        return res