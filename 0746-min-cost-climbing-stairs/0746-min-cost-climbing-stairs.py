class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        dp = {}

        def climbRecursive(pos,cost):
            if pos == len(cost)-1:
                return cost[pos]
            
            if pos >= len(cost):
                return 0

            if pos in dp:
                return dp[pos]

            current_cost = cost[pos]

            dp[pos] = current_cost + min(climbRecursive(pos+1,cost),climbRecursive(pos+2,cost))

            return dp[pos]
        
        return min(climbRecursive(0,cost), climbRecursive(1,cost))