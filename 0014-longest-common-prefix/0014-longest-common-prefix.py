class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        prefix = strs[0]
        for _, word in enumerate(strs,start = 1):
            right = 0
            while right < len(prefix) and right < len(word) and prefix[right] == word[right]:
                right += 1
            prefix = prefix[:right]
        return prefix

