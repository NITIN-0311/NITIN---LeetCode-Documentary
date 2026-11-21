class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        k = k % len(nums) 
        right = len(nums)-k
        left = 0
        q = deque()

        while right < len(nums):
            q.append(nums[left])
            nums[left] = nums[right]
            right += 1
            left += 1

        while left < len(nums):
            q.append(nums[left])
            left += 1
        
        left = k

        while left < len(nums):
            nums[left] = q.popleft()
            left += 1
        return nums