class Solution:
    def findSubsequences(self, nums: list[int]) -> list[list[int]]:
        res = set()

        def generate(i, subseq):
            nonlocal res

            if len(subseq) > 1:
                if subseq[-1] < subseq[-2]:
                    return

            if i >= len(nums):
                if len(subseq) > 1:
                    res.add(subseq[:])                
                return 

            generate(i+1,subseq + tuple([nums[i]]))

            generate(i+1,subseq)
                                                                
        generate(0,tuple())

        return list(map(list,res))