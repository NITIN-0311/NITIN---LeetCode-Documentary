class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        
        left, right = 0, 1

        while left < len(nums) and right < len(nums):

            if nums[left] == 0:
                while right < len(nums)-1 and nums[right] == 0:
                    right += 1
    
                nums[left], nums[right] = nums[right], nums[left]

            left += 1
            right += 1

        return nums
                

            