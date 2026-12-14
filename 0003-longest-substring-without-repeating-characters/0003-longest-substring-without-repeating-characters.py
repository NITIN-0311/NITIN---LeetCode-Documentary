class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        res = 0
        h = {}
        for right in range(len(s)):
            char = s[right]
            if char in h:
                left = max(left, h[char] + 1)
            window = (right - left) + 1
            res = max(window,res)
            h[char] = right
        
        return res