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

        ptr1,ptr2=0,0

        while ptr1<len(nums1) and ptr2<len(nums2):
            if nums1[ptr1]==nums2[ptr2]:
                return nums1[ptr1]
            
            if nums1[ptr1]>nums2[ptr2]:
                ptr2+=1
            else:
                ptr1+=1

        return -1
                
        
        