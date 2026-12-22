class Solution:
    def resultingString(self, s: str) -> str:
        def isAdjacent(char1,char2):
            diff = abs(ord(char1) - ord(char2))
            if diff == 1 or diff == 25:
                return True            
            return False

        stack = []

        for i in range(len(s)):
            if stack and isAdjacent(stack[-1],s[i]):
                stack.pop()
            else:
                stack.append(s[i])
                
        return ''.join(stack)
        