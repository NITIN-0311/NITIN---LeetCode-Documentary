class Solution:
    def maxArea(self, height: list[int]) -> int:
        max_area = 0
        left, right = 0, len(height)-1

        def area(b,h):
            return h * b

        while left < right :
            b = right - left
            h = min(height[left],height[right])

            max_area = max(max_area, area(b,h))

            if height[left] < height[right]:
                left += 1
            else:
                right -= 1
                
        return max_area


        