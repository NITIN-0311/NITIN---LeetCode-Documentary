class Solution:
    def reverseString(self, s: list[str]) -> None:
        left, right = 0, len(s)-1
        
        while left < right:
            s[left], s[right] = s[right], s[left]

            right-=1
            left+=1
        
        return s