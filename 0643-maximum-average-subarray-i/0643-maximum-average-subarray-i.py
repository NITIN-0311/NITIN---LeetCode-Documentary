class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:

        window = sum(nums[:k])
        global_max = window
        
        left = 0
        for right in range(k,len(nums)):
            window =  window - nums[left] + nums[right]
            global_max = max(global_max, window)
            left += 1
    
        return global_max / k            
                       