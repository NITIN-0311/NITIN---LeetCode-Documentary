class Solution:
    def numWaterBottles(self, numBottles: int, numExchange: int) -> int:
        
        total = numBottles
        extra = 0

        while numBottles//numExchange > 0:
            exchanged = (numBottles)//numExchange
            extra = numBottles % numExchange

            total = total + exchanged
            numBottles = exchanged+extra
        
        return total