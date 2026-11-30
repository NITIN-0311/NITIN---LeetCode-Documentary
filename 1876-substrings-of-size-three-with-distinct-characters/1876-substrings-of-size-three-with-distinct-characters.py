class Solution:
    def countGoodSubstrings(self, s: str) -> int:

        window, substring_lengths = {}, {}
        left = 0
        for right in range(len(s)):
            char = s[right]

            if char in window:
                if window[char] >= left:
                    left = window[char] + 1
            
            window[char] = right                            
            length = right - left + 1
            substring_lengths[length] = substring_lengths.get(length,0) + 1

            if length == 3:
                left += 1

        '''
        longest = 0
        for length in substring_lengths:
            if length > longest:
                longest = length
        '''
        if 3 in substring_lengths:
            return substring_lengths[3]
        return 0


                

        