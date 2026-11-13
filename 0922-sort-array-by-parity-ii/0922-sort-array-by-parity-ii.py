class Solution:
    def sortArrayByParityII(self, nums: list[int]) -> list[int]:
        left , right = 1, 0

        for i in range(len(nums)):
            if i % 2 == 0 and  nums[i] % 2 != 0:
                while left < len(nums) and nums[left] % 2 != 0:
                    left += 2
                nums[i], nums[left] = nums[left], nums[i]
                left += 2

            elif i % 2 != 0 and nums[i] % 2 == 0:
                while right < len(nums) and nums[right] % 2 == 0:
                    right += 2
                nums[i], nums[right] = nums[right], nums[i]
                right += 2            
        return nums
        