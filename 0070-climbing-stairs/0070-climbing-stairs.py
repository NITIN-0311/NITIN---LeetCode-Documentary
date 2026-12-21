class Solution:
    def climbStairs(self, n: int) -> int:
        dp = {}
        def climbRecursive(current):
            if current == n:
                return 1
            
            if current > n:
                return 0
            
            if current in dp:
                return dp[current]

            dp[current] = climbRecursive(current+1) + climbRecursive(current+2)

            return dp[current]
    
        return climbRecursive(0)
    
