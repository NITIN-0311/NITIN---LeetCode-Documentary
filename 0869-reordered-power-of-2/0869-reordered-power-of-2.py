class Solution:
    def reorderedPowerOf2(self, n: int) -> bool:
        
        power = 0
        power_value = 0        
        target = sorted(str(n))
        
        while len(str(n)) >= len(str(power_value)):
            power_value = pow(2,power)
            if sorted(str(power_value)) == target:
                return True
            power += 1

        return False
        
