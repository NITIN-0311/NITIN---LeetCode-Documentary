class Solution:
    def sortArrayByParityII(self, nums: list[int]) -> list[int]:
        odd, even = 1, 0

        while odd < len(nums) > even:
            if nums[odd] % 2 != 0:
                odd += 2
            elif nums[even] % 2 == 0:
                even += 2
            else:
                nums[even], nums[odd] = nums[odd], nums[even]
                even += 2
                odd += 2
        return nums