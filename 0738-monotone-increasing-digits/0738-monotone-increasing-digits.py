class Solution:
    def monotoneIncreasingDigits(self, n: int) -> int:
        if n==0:
            return 0

        digits = list(map(int,str(n)))

        for i in range(len(digits)-1,0,-1):
            if digits[i] < digits[i-1]:
                digits[i-1] -= 1
                j = i
                while j < len(digits):
                    digits[j] = 9
                    j += 1
        return int("".join(map(str,digits)))


            
