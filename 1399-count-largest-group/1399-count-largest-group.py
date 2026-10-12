class Solution:
    def countLargestGroup(self, n: int) -> int:
        groups = {}

        for number in range(1,n+1):
            sum_of_digits = 0
            original = number

            while number > 0:
                sum_of_digits += number % 10
                number //= 10
            groups[sum_of_digits]=groups.get(sum_of_digits,0)+1

        max_size = max(groups.values())
        return list(groups.values()).count(max_size)

