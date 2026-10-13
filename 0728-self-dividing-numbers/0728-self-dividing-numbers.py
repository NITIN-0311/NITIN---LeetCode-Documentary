class Solution:
    def selfDividingNumbers(self, left: int, right: int) -> list[int]:
        res = []
        for number in range(left,right+1):

            original = number

            while number > 0:
                divider = number % 10
                if divider == 0 or (original % divider) != 0:
                    break
                number //= 10
            
            if number == 0:
                res.append(original)
        
        return res

