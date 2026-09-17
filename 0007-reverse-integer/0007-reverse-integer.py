class Solution:
    def reverse(self, x: int) -> int:
        INT_MIN = -(2**31)
        INT_MAX = (2**31)-1
        
        x_char = str(x)
        res = 0

        if x_char[0] == '-':
            res = -int(x_char[:0:-1])
        else:
            res = int(x_char[::-1])
        print("min ",INT_MIN)
        print("max ",INT_MAX)
        if not (INT_MIN <= res <= INT_MAX):
            return 0
        return res
       

        