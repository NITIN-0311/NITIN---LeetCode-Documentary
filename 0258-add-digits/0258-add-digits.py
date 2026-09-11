class Solution:
    def addDigits(self, num: int) -> int:
        
        while num > 0:
            total = 0            
            while num > 0:
                total = total + (num%10)
                num//=10            
            if total < 10:
                return total
                
            num = total

        return num   
        

