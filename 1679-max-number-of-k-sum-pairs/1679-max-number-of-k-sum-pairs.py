class Solution:
    def maxOperations(self, nums: List[int], k: int) -> int:
        complements = {}
        pair = 0
        for n in nums:
            comp = k - n
            if comp in complements and complements[comp] > 0:
                complements[comp]-=1
                pair += 1
            else:
                complements[n] = complements.get(n,0) + 1
        return pair
        