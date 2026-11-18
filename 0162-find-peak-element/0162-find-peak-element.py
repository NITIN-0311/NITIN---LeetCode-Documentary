class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        m = max(nums)
        return nums.index(m)
        