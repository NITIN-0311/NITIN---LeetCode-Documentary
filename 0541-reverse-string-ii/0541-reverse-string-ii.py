class Solution:
    def reverseStr(self, s: str, k: int) -> str:
        if k > len(s):
            return s[::-1]

        rev = []    

        i = 0

        while i*2*k < len(s): 
            rev_start = (i*2*k)
            rev_end = rev_start + k 

            rev.append(s[rev_start:rev_end][::-1])
            rev.append(s[rev_end:rev_end+k])

            i += 1

        return ''.join(rev)
        

        
