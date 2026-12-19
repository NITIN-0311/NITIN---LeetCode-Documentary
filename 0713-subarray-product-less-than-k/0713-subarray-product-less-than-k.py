class Solution:
    def numSubarrayProductLessThanK(self, nums: list[int], k: int) -> int:
        window = 1
        left = 0
        subarrays = 0
        for right in range(len(nums)):
            window = window * nums[right]
            while window >= k and left <= right:
                window = window // nums[left]
                left += 1
            print('left ',left,' right ',right)
            subarrays += (right-left+1)

        return subarrays