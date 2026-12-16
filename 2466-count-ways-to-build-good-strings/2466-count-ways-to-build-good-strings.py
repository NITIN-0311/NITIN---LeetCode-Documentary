class Solution:
    def countGoodStrings(self, low: int, high: int, zero: int, one: int) -> int:
        count = 0
        dp = {}
        @cache
        def buildRecursive(length):
            nonlocal count, dp

            if length > high:
                return 0
            
            if length in dp:
                return dp[length]

            ways = 1 if length >= low else 0

            ways += buildRecursive(length + zero )
            ways += buildRecursive(length + one)

            dp[length] = ways % (pow(10,9) + 7)

            return dp[length]
            
        return buildRecursive(0)

