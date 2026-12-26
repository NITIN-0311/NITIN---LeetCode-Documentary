class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        dp = {}

        def climbRecv(pos):            
            if pos == len(cost)-1:
                return cost[pos]
            
            if pos >= len(cost):
                return 0
            
            if pos in dp:
                return dp[pos]

            local_cost = cost[pos] + min(climbRecv(pos+1),climbRecv(pos+2)) 

            dp[pos] = local_cost

            return local_cost

        return min(climbRecv(0),climbRecv(1)) 