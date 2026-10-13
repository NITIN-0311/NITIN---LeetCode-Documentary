class Solution:
    def countLargestGroup(self, n: int) -> int:
        #Array based appproach
        groups = [0]*37

        for number in range(1,n+1):
            sum_of_digits = 0

            while number > 0:
                sum_of_digits += number % 10
                number //= 10
            groups[sum_of_digits] += 1

        max_size = max(groups)
        return groups.count(max_size)

        """
        What did I learn from this problem
            1.We can using hashmap for grouping problems
            2.dictionary.values(), list.count() helps to reduce code lines
            and increases readability
        """