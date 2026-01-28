class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        l,r=0,0

        while l<len(nums):
            print(f"L {l} R {r}")
            if nums[l]==0:
                r=l+1
                while r<len(nums) and nums[r]==0:
                    r+=1
                if r>=len(nums):
                    return nums
                nums[l],nums[r]=nums[r],nums[l]               
            l+=1
        return nums