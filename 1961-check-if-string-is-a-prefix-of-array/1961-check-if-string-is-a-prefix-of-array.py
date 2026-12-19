class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        if s == '' and (len(words) > 0 and words[0] == ''):
            return True

        right = 0
        for word in (words):
            for i,char in enumerate(word):
                if char == s[right]:
                    right += 1

                    if right == len(s):
                        if i == (len(word)-1):
                            return True
                        return False
                else:
                    return False

        return False
        