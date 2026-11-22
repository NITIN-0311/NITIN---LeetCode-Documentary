class Solution:
    def checkString(self, s: str) -> bool:
        left = 0

        while left < len(s):
            if s[left] != 'a':
                break
            left += 1

        while left < len(s):
            if s[left] == 'a':
                return False
            left += 1                
        return True