class Solution:
    def reverse(self, x: int) -> int:
        INT_MIN = -(2**31)
        INT_MAX = (2**31)-1

        sign = False
        if x < 0:
            sign = True
        x = abs(x)

        res = 0
        while x > 0:
            res = (res * 10) + (x % 10)
            x //= 10
        
            if not (INT_MIN <=res <= INT_MAX):
                return 0
        if sign:
            return -res
        return res
    
            
            


        
            
            