class Solution:
    def secondHighest(self, s: str) -> int:
        nums = set()
        for c in s:
            if c.isdigit():
                nums.add(c)
        
        if len(nums) <= 1:
            return -1
        return int(sorted(nums,reverse=True)[1])
        
        