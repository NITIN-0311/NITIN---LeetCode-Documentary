class Solution:
    def countGoodSubstrings(self, s: str) -> int:
        res = 0
        for i in range(len(s)-3+1):
            if len(set(s[i:i+3])) == 3:
                res += 1
        return res

        



                

        