class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        available_conversion = k
        consecutive_length = 0
        left = 0
        zero=0

        for right in range(len(nums)):
            if nums[right]==0:
                zero+=1
            while zero>k:
                if nums[left]==0:
                    zero-=1
                left+=1
            #if nums[right] == 0:
            #   if available_conversion > 0:
            #       available_conversion -= 1
            #   else:
            #       left += 1
            consecutive_length = max(consecutive_length, right - left + 1)
        return consecutive_length
            
            
