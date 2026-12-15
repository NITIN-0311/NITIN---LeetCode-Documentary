class Solution:
    def countAlternatingSubarrays(self, nums: List[int]) -> int:
        count = 1
        left = 0
        unique = {}
        for right in range(1,len(nums)):
            if nums[right] == nums[right-1]:
                left = right
                count += 1
            else:
                count += (right-left+1)
        return count