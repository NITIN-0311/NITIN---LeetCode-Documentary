class Solution(object):
    def findLHS(self, nums):
        nums.sort()
        l,r=0,1
        longest=0
        while r<len(nums):
            while nums[r]-nums[l]>1:
                l+=1
            if nums[r]-nums[l]==1:
                longest=max(longest,(r-l)+1)
            r+=1
        return longest
            




        