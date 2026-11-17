class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        
        def bisect_left(left,right):
            while left <= right:
                mid = (left+right)//2
                                
                if nums[mid] >= target:
                    right = mid - 1        
                else:
                    left = mid + 1
                    
            return left if (left < len(nums) and nums[left] == target) else -1


        first = bisect_left(0,len(nums)-1) 

        if first == -1:
            return [-1,-1]
        
        def bisect_right(left,right):
            while left < len(nums) and left <= right:

                mid = (left+right)//2                                

                if nums[mid] <= target:
                    left = mid + 1        
                else:
                    right = mid - 1            
                    
            return left - 1 if (left > 0 and nums[left-1] == target) else -1
 

        last = bisect_right(0,len(nums)-1)

        return [first,last]

        
        