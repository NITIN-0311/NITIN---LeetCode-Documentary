class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res=[]
        n=len(nums)        
        def backtrack(path,remaining):
            if not remaining:
                res.append(list(path))
                return
            
            for i in range(len(remaining)):
                backtrack(path+[remaining[i]],remaining[:i]+remaining[i+1:])
                
        backtrack([],nums)

        return res
    

        