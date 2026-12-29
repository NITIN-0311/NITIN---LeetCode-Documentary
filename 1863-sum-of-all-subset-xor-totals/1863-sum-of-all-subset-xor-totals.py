class Solution:
    def subsetXORSum(self, nums: list[int]) -> int:
        res = 0
        def generate(pos,total,path):
            nonlocal res
            if pos >= len(nums):
                res = res + total
                return

            path.append(nums[pos])
            generate(pos+1,total ^ nums[pos],path)
            path.pop()

            generate(pos+1,total,path)

        generate(0,0,[])
        return res


