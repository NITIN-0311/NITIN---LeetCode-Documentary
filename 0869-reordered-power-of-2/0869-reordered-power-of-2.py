class Solution:
    def reorderedPowerOf2(self, n: int) -> bool:
        if n == 1:
            return True
        digits = list(map(int,str(n)))
        digits.sort()
        power = (len(digits)*2)
        power_value = pow(2,power)

        while len(str(power_value)) <= len(digits):
            current = list(map(int,str(power_value)))
            current.sort()
            if current == digits:
                return True            
            power+=1
            power_value = pow(2,power) 

        return False
