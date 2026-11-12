class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:

        if len(s) > len(t):
            return False

        left = 0
        right = 0
        while right < len(t) and left < len(s):
            if t[right] == s[left]:
                left+=1
            right += 1
        if left == len(s):
            return True
        return False