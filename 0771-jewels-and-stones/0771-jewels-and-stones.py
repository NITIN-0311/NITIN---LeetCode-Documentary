class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        jewels_list = set(jewels)
        count=0
        for stone in stones:
            if stone in jewels_list:
                count+=1
        return count