class Solution:
    def secondHighest(self, s: str) -> int:
        nums = set()
        for c in s:
            if c.isdigit():
                nums.add(c)
        
        res = sorted(nums,reverse=True)
        print(res)
        if len(res) <= 1:
            return -1

        return int(res[1])
        
        