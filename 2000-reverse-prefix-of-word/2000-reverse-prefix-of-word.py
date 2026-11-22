class Solution:
    def reversePrefix(self, word: str, ch: str) -> str:
        splitter = 0
        while splitter < len(word):
            if word[splitter] == ch:
                break
            splitter += 1

        if splitter == len(word):
            return word  
                  
        prefix = ''
        right = splitter
        
        while right >= 0:
            prefix = prefix + word[right]
            right -= 1
        return prefix + word[splitter+1:]
        
            
            