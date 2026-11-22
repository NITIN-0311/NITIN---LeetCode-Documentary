class Solution:
    def checkString(self, s: str) -> bool:

        if len(s) == 1:
            return True
            
        for left in range(len(s)-1):
            if s[left] == 'b' and s[left+1] == 'a':
                return False

        return True
