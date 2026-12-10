class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        stack = [0]
        res = [-1] * len(nums)

        for right in range(1,(2*len(nums))):

            index = (right%len(nums))

            while stack and nums[stack[-1]] < nums[index]:
                top = stack[-1]
                res[top] = nums[index]
                stack.pop()

            if right < len(nums):
                stack.append(right)

        return res

                
