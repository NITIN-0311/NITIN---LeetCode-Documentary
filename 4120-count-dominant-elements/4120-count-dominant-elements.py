class Solution:
    def countDominantElements(self, nums: list[int]) -> int:
        total = 0
        for i in range(len(nums)):
            neighbour_avg = 0
            if i > 0:
                neighbour_avg = nums[i-1]
                if i + 1 < len(nums):
                    neighbour_avg = (nums[i+1] + neighbour_avg) / 2
            elif i + 1 < len(nums):
                neighbour_avg = nums[i+1] 
            
            if nums[i] >= neighbour_avg:
                print(f'i : {i}')
                total += 1

        return total
            
            

                
        
        