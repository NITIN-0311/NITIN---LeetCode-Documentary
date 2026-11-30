class Solution:
    def countGoodSubstrings(self, s: str) -> int:

        window, substring_lengths = {}, {}
        left = 0
        for right in range(len(s)):
            char = s[right]

            if char in window and window[char] >= left:
                left = window[char] + 1
            
            window[char] = right                            
            length = right - left + 1

            if length == 3:
                substring_lengths[length] = substring_lengths.get(length,0) + 1
                left += 1

        if 3 in substring_lengths:
            return substring_lengths[3]
        return 0


                

        