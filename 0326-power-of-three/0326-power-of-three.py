class Solution:
    def isPowerOfThree(self, n: int) -> bool:
        global_n = n
        def divide(n, power):
            if n == 1:
                return True
            if n <= 0:
                return False

            return divide(n/3, power + 1)
        
        return divide(n,0)
                  
        