class Solution:
    def numberOfSteps(self, num: int) -> int:
        def reduce_num(n,steps):
            if n <= 0:
                return steps
            
            if n % 2 != 0:
                return reduce_num(n-1,steps + 1)
            else:
                return reduce_num(n/2, steps + 1)

        return reduce_num(num,0)

        