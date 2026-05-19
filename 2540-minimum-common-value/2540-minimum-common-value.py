from bisect import bisect_left

class Solution(object):
    def getCommon(self, nums1, nums2):
        """
        return mininum common integar     
        logic
            place a pointer for nums1 and nums2
            
            if nums1[ptr1]==nums2[ptr2]
                return nums[ptr2]
            
            if nums1[ptr1]>nums2[ptr2]:
                then - nums2[ptr] doesnt exist in nums1
            else:
        """

        for n in nums1:
            idx=bisect_left(nums2,n)

            if idx<len(nums2) and nums2[idx]==n:
                return n
        
        return -1

        ptr1,ptr2=0,0

        while ptr1<len(nums1) and ptr2<len(nums2):
            if nums1[ptr1]==nums2[ptr2]:
                return nums1[ptr1]
            
            if nums1[ptr1]>nums2[ptr2]:
                ptr2+=1
            else:
                ptr1+=1

        return -1
                
        
        