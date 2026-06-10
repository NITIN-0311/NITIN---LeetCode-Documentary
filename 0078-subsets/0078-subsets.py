class Solution(object):
    def subsets(self, nums):
        temp,res=[],[]
        n=len(nums)
        def backtrack(i):
            if i==n:
                res.append(temp[:])
                return 
        
            backtrack(i+1)

            temp.append(nums[i])
            backtrack(i+1)
            temp.pop()

        backtrack(0)
        return res
    