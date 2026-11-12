class Solution:
    def duplicateZeros(self, nums: list[int]) -> None:
        queue = deque()
        left = 0
        while left < len(nums):
    
            if queue:
                queue.append(nums[left])
                nums[left] = queue.popleft()
            if nums[left] == 0 and left + 1 < len(nums):
                queue.append(nums[left+1])
                nums[left+1]=0
                left+=1
            left+=1

       