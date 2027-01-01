class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        h = {}
        for char in arr:
            h[char] = h.get(char,0) + 1
        
        for key in h:
            if h[key] == 1:
                if k == 1:
                    return key
                k -= 1
        return ''