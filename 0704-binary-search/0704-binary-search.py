class Solution:
    def search(self, nums: list[int], target: int) -> int:
        
        def search_recursive(left, right):

            if(left > right):
                return -1
            mid = (left + right) // 2
            
            if nums[mid] == target:
                return mid
            
            if nums[mid] < target :
                return search_recursive(mid+1, right)
            else:
                return search_recursive(left,mid-1)
            
        return search_recursive(0,len(nums)-1)
        