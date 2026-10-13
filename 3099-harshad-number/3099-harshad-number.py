class Solution:
    def sumOfTheDigitsOfHarshadNumber(self, x: int) -> int:
        original = x
        total = 0
        while x > 0:
            total += (x % 10)
            x //= 10
        
        if total !=0 and original % total == 0:
            return total
        return -1
