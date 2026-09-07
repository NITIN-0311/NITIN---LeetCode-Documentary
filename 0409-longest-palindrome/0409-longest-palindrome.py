class Solution:
    def longestPalindrome(self, s: str) -> int:
        
        '''
        def expand(left:int,right:int)->int:
            l=0
            while left >=0  and right < len(s):
                if s[left] != s[right]:
                    return right-left+1
                left-=1;right+=1
            return right+1

        length=0

        for chosen_index in range(len(s)):

            odd = expand(chosen_index,chosen_index)
            even = expand(chosen_index,chosen_index+1)
            print(f'index {chosen_index} odd {odd} even {even}')
            length = max(odd,even)

        return length
        '''
        freq = dict()

        for char in s:
            freq[char] = freq.get(char,0) + 1
        
        flag=0
        max_length=0
        for key in freq:
            if freq[key] % 2 == 1:
                flag=1            
            max_length = max_length + freq[key]//2

        return (max_length*2) + flag
            