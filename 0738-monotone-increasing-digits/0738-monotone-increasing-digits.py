class Solution:
    def monotoneIncreasingDigits(self, n: int) -> int:
        if n==0:
            return 0

        digits = []
        while n > 0:
            digits.append( (n%10) )
            n //= 10
        digits.reverse()
        res = ''

        for i in range(len(digits)-1,0,-1):
            if digits[i] < digits[i-1]:
                digits[i-1] -= 1
                j = i
                while j < len(digits):
                    digits[j] = 9
                    j += 1
                #digits[i:] = [9] * (len(digits)-i)
        
        return int("".join(map(str,digits)))

        """
        if n == 0:
            return 0
    
        def isIncreasing(n):
            digits = []
            while n > 0:
                digits.append( (n%10) )
                n //= 10

            digits.reverse()
            greatest = -1

            for digit in digits:
                if digit < greatest:
                    return False
                greatest = digit
            return True

        while n > 0:
            if isIncreasing(n):
                return n
            n-=1
        """

            
