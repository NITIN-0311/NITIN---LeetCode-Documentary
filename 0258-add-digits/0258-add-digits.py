class Solution:
    def addDigits(self, num: int) -> int:
        
        def add_digits(n):
            if n <= 0:
                return 0
            return n % 10 + add_digits(n//10)

        while num > 9:
            num = add_digits(num)
        return num