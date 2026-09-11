class Solution:
    def countDigits(self, num: int) -> int:

        digits_count=0 
        store = num
        while num > 0:
            last_digit = num%10

            if store % last_digit == 0:
                digits_count+=1
            num = num // 10

        return digits_count
        