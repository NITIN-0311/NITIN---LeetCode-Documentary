class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        window = 0  
        left = 0   
        ones_length = float('-inf')

        for right in range(len(nums)):
            window = window + nums[right]

            while window + 1 < right - left + 1:
                window = window - nums[left]
                left += 1  
            ones_length = max(ones_length,window)              
        return ones_length if ones_length < len(nums) else ones_length - 1