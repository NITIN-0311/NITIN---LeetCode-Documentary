class Solution:
    def countGoodSubstrings(self, s: str) -> int:
        substrings = []
        for i in range(len(s)-3+1):
            substrings.append(set(s[i:i+3]))
        
        res = 0

        for strings in substrings:
            if len(strings) == 3:
                res += 1
        return res

        



                

        