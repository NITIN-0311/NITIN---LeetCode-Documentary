class Solution:
    def letterCasePermutation(self, s: str) -> list[str]:
        res = []
        def build(pos, current):
            nonlocal res
            if pos >= len(s):
                toString = ''.join(current)
                res.append(toString)
                return 
            
            if s[pos].isalpha():
                char = s[pos]
                build(pos+1, current + [char.lower()])
                build(pos+1, current + [char.upper()])
            else:
                current.append(s[pos])
                build(pos+1, current)
        
        build(0,[])
        return res
                
                







        