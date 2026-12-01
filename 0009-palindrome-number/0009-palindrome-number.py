class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False
        

        def reverse(n, total):
            if n <= 0:
                return total 
            
            return reverse( n//10 ,(10 * total) + (n%10))

        return x == reverse(x,0) 