class Solution:
    def subtractProductAndSum(self, n: int) -> int:
        total,product=0,1

        while n>0:

            total = total + (n % 10)
            product = product * (n % 10)

            n = n // 10

        return product - total