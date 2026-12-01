class Solution:
    def judgeSquareSum(self, c: int) -> bool:
        complements = set()
        for a in range(int(math.sqrt(c)+1)):
            complements.add((a*a))
            if c - (a*a) in complements:
                return True
        return False


        
        