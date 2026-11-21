class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        res = []
        seen = set(nums1)

        for n in set(nums2):
            if n in seen:
                res.append(n)
        return res