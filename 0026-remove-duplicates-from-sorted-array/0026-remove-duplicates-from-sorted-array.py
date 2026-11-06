class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        '''
            1.increasing order elements
            2.first k elements should be unique
        '''

        left, right = 0, 1
        
        while right < len(nums):
            if nums[left] != nums[right]:
                nums[left+1] = nums[right]
                left+=1
            right+=1
        return left+1
             
            