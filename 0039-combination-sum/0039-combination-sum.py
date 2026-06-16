class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:

        """
        Why Backtracking
            1.target requires n number of calculations
            2.If the sum exceeds we need to remove that number
            and then again progress it(pruning)

        1.At each index either choose of not choose
        2.If sum exceeds target prune it
        3.If sum==7 add it to the result 

        """
        res=[]
        tmp=[]
        def explore(index,tmp):
            print(tmp)
            if index >=len(candidates) or sum(tmp)>target:
                return
            
            if sum(tmp)==target:
                res.append(tmp[:])
                return
            
            explore(index+1,tmp)

            tmp.append(candidates[index])
            explore(index,tmp)
            #explore(index+1,tmp)
            tmp.pop()

        explore(0,tmp)
    
        return res




        