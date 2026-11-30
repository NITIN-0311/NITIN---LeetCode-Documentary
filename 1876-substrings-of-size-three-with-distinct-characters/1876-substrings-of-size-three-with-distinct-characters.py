class Solution:
    def countGoodSubstrings(self, s: str) -> int:

        window, substring_lengths = {}, {}
        left = 0
        k = 3
        for right in range(len(s)):
            char = s[right]

            if char in window and window[char] >= left:
                left = window[char] + 1
            
            window[char] = right                            
            length = right - left + 1

            if length == k:
                substring_lengths[length] = substring_lengths.get(length,0) + 1
                left += 1

        if substring_lengths:
            return substring_lengths[k]
        return 0


                

        