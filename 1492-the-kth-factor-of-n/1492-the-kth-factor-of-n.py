class Solution:
    def kthFactor(self, n: int, k: int) -> int:
        divisor = 1
        nth_factor = 0
        while divisor <= n and nth_factor < k:
            if n % divisor == 0:
                nth_factor += 1                
            divisor+=1
        
        if nth_factor < k:
            return -1
        return divisor - 1
        
        