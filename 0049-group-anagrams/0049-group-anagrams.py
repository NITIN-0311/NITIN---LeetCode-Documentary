class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        h = {}
        
        for string in strs:
            key = ''.join(sorted(string))
            h.setdefault(key,[]).append(string)
        
        return [h[key] for key in h]
            