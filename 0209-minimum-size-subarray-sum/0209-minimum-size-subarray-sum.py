class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        
        left = 0
        window = 0
        minimal_length = float('inf')

        for right in range(len(nums)):
            window += nums[right]

            while left <= right and window >= target:
                minimal_length = min((right - left + 1),minimal_length)

                window = window - nums[left]
                left += 1

        return 0 if minimal_length == float('inf') else minimal_length