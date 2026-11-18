class Solution:
    def search(self, nums: list[int], target: int) -> bool:
        def binary_search(left,right):
            while left <= right:
                mid = (left+right)//2

                if nums[mid] == target:
                    return True

                if nums[mid] < target:
                    left = mid + 1
                else:
                    right = mid - 1  
            
            return False
        
        decreasing_position = 0

        while decreasing_position < len(nums)-1:
            if nums[decreasing_position] > nums[decreasing_position+1]:                
                break
            decreasing_position += 1 
        
        if binary_search(0,decreasing_position):
            return True
        return binary_search(decreasing_position+1, len(nums)-1)
        
