class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        left,size = 0,0
        for right in range(len(nums)):
            if nums[right] != 1:
                left = right + 1
            size = max(size,right-left+1)
        return size
