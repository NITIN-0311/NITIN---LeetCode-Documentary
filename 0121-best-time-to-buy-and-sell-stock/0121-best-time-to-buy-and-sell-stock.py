class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        mp = 0
        minn = prices[0]

        for p in prices:
            minn = min(p,minn)
            mp = max(mp,p-minn)
        return mp
        