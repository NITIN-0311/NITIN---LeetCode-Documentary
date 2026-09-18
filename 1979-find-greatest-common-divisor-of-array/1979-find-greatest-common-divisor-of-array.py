class Solution:
    def findGCD(self, nums: List[int]) -> int:
        greater , smaller = max(nums), min(nums)
        gcd = smaller
        while gcd > 1:
            if (greater % gcd == 0) and (smaller % gcd ==0):
                return gcd
            gcd-=1
        return gcd

