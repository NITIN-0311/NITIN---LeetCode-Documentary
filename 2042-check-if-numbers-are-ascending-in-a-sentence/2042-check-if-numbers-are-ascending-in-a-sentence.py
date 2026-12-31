class Solution:
    def areNumbersAscending(self, s: str) -> bool:
        prev = float('-inf')
        i = 0
        while i < len(s):
            char = s[i]
            res = 0
            while i < len(s) and 47 < ord(s[i]) < 58:
                res = (res * 10) + (ord(s[i]) - 48)                
                i += 1
            if res > 0:
                print(res)
                if prev >= res:  
                    print(prev,' ',res)                  
                    return False
                prev = res  
                
            i += 1
        return True