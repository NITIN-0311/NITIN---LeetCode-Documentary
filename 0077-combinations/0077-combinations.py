class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        res = []
        def generate(cmb, i):
            nonlocal res
            if len(cmb) == k:
                res.append(cmb[:])
                return
            
            if i > n:
                return
            
            cmb.append(i)
            generate(cmb, i+1)
            cmb.pop()

            generate(cmb,i+1)
        
        generate([], 1)
        return res