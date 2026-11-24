class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        available_conversion = k
        consecutive_length = 0
        q = deque()
        left = 0
        for right in range(len(nums)):
            if nums[right] == 0:
                q.append(right)
                if available_conversion > 0:
                    available_conversion -= 1
                else:
                    left = q.popleft() + 1
            consecutive_length = max(consecutive_length, right - left + 1)

        return consecutive_length
            
            
