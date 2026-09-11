class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        
        if n <= 0 :
           return False

        while n > 1 :
            remainder = n % 2
            if remainder != 0:
                print(f"false for {n}")
                return False
            n = n//2
        return True
            