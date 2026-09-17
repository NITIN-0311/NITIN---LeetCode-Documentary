class Solution:
    def reverse(self, x: int) -> int:
        INT_MIN = -(2**31)
        INT_MAX = (2**31)-1

        max_place = -1   
        sign = False

        if x < 0:
            sign = True

        x = abs(x)
        store = x        

        while store > 0:
            store //= 10
            max_place+=1

        res=0

        print("x val",x)

        while max_place >=0:

            last_num = x % 10
            res += last_num * (10**max_place)
            print("res ",res)

            if not (INT_MIN <= res <= INT_MAX):
                return 0

            max_place -=1
            x//=10

        if sign:
            return -res
        return res
            
            


        
            
            