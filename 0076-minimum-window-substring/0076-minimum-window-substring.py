class Solution:

    def minWindow(self, s: str, t: str) -> str:

        required = {}
        for char in t:
            required[char] = required.get(char, 0) + 1

        res = ''
        window = {}
        left = 0

        def check_updated_window(left,right):
            nonlocal res  
            for char in required:
                if char not in window or window[char] < required[char]:
                    return         
            if res == '':
                res = s[left:right+1]
            elif (right-left+1) < len(res):
                res = s[left:right+1]
        
        
        for right in range(len(s)):   
            char = s[right]
            window[char] = window.get(char, 0) + 1         

            while not s[left] in required and left < right:
                left += 1
                while s[left] in required and window[s[left]] > required[s[left]]:
                    left += 1
                    window[s[left]] -= 1
            
            while s[left] in required and window[s[left]] > required[s[left]]:
                window[s[left]] -= 1
                left += 1                    
                while not s[left] in required and left < right:
                    left += 1
                            
            check_updated_window(left,right)

        return res 



        