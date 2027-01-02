class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        occurance = [-1] * len(nums)
        for n in nums:
            if occurance[n-1] == -1:
                occurance[n-1] = n
            else:
                return n
        
        