class Solution:
    def countLargestGroup(self, n: int) -> int:
        groups = {}

        for number in range(1,n+1):
            sum_of_digits = 0
            original = number

            while number > 0:
                sum_of_digits += number % 10
                number //= 10
            belonged_group = groups.get(sum_of_digits,[])
            belonged_group.append(original)

            groups[sum_of_digits] = belonged_group

        max_groups_count = 0
        max_group_size = 0

        for group in groups:
            if len(groups[group]) > max_group_size:
                max_group_size = len(groups[group])
                max_group_count = 1
            elif len(groups[group]) == max_group_size:
                max_group_count += 1
        return max_group_count

