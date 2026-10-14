class Solution:
    def maximumSwap(self, num: int) -> int:
        """
        Approach (wrong)
        1.Find 1st two largest number with its position
        2.Swap the first and second number with first 2 index respectively

        Implementation
        1.List type can be used to find the max numbers and swap its positions

        Approach
        1.Sort the number in descending order
        2.Compare the sorted number with given input number
        3.If any number mismatches, then
            swap that number
            
        """
        nums = []
        possible_maximum = []
        for n in str(num):
            nums.append(int(n))
            possible_maximum.append(int(n))
        
        possible_maximum.sort(reverse=True)

        for pos in range(len(nums)):

            if possible_maximum[pos] > nums[pos]:
                number = possible_maximum[pos]
                index = (len(nums)-1) - nums[::-1].index(number)

                nums[pos],nums[index] = nums[index],nums[pos]
                break

        return int(("".join(list(map(str,nums)))))
