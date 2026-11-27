class Solution:
    def fourSum(self, nums: list[int], target: int) -> list[list[int]]:
        nums.sort()
        res = []
        for outer in range(len(nums)):
            if outer > 0 and nums[outer-1] == nums[outer]:
                continue
            for inner in range(outer+1,len(nums)):
                if inner > outer + 1 and nums[inner] == nums[inner-1]:
                    continue
                left, right = inner + 1, len(nums)-1

                while left < right:
                    total = nums[left] + nums[right] + nums[outer] + nums[inner]

                    if total == target:
                        res.append([nums[outer],nums[inner],nums[left],nums[right]])
                        left+=1
                        right-=1

                        while left < right and nums[left] == nums[left-1]:
                            left += 1

                        while left < right and nums[right] == nums[right+1]:
                            right -=1
                
                    elif total > target:
                        right -=1

                    else:
                        left += 1

               

                    
                    
                    
        return res