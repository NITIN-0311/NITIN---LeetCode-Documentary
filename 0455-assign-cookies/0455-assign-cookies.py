class Solution:
    def findContentChildren(self, g: list[int], s: list[int]) -> int:
        g.sort()
        s.sort()

        i = 0
        j = 0
        count = 0

        while i < len(s) and j < len(g):
            cookie = s[i]
            
            if cookie >= g[j]:
                count +=1 
                j += 1
            
            i+= 1
        return count

             