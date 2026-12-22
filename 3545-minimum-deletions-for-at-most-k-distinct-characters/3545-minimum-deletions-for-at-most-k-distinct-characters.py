class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        h = {}
        for char in s:
            h[char] = h.get(char,0) + 1

        freqs = sorted(h.items(),key = lambda chars:chars[1])

        deletions = 0
        i = 0
        while len(h) > k:
            key, occurance = freqs[i] 
            deletions += occurance
            del h[key]
            i += 1
        return deletions

        