class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        window = sum(nums[:k])
        global_max = window        

        for right in range(k,len(nums)):
            print('window ',window)
            window =  window - nums[right-k] + nums[right]
            global_max = max(global_max, window)

        return global_max / k            
                       