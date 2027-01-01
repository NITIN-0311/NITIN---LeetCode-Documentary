class Solution:
    def jump(self, nums: list[int]) -> int:
        dp = {}

        def jump_recursive(pos):
            if pos == len(nums)-1:
                return 0

            if pos in dp:
                return dp[pos]

            if pos >= len(nums):
                return float('inf')
                        
            if nums[pos] == 0:
                return float('inf')

            costs = []
            for i in range(1,nums[pos]+1):
                jump = pos+i
                cost =  1 + jump_recursive(jump)
                costs.append(cost)
            minimum = min(costs) 

            dp[pos] = minimum
            return dp[pos]

        return jump_recursive(0)


