class Solution:
    def subsetXORSum(self, nums: list[int]) -> int:
        res = 0
        def generate(pos,total):
            nonlocal res
            if pos >= len(nums):
                res = res + total
                return
            generate(pos+1,total ^ nums[pos])
            generate(pos+1,total)

        generate(0,0)
        return res


