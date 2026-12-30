class Solution:
    def subsetsWithDup(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        subsets = set()

        def build_subsets(subset,pos):
            if pos >= len(nums):
                subsets.add( subset[:] )
                return

            include = tuple([nums[pos]])
            build_subsets( subset + include, pos+1)
            build_subsets(subset,pos+1)

        build_subsets(tuple(),0)
        return [] + list(map(list,subsets))