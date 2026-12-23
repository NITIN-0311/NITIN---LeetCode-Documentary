class Solution:
    def findLength(self, nums1: list[int], nums2: list[int]) -> int:
        max_len = 0
        base = 101; mod = 10**9
        
        def subarray_hash(nums):
            subarrays_set = set()
            for i in range(len(nums)):
                local_hash = 0
                for j in range(i,len(nums)):                                           
                    local_hash = (local_hash * base) + nums[j]
                    local_hash %= mod
                    subarrays_set.add((local_hash,j-i+1))                       
            return subarrays_set
        
        hash1, hash2 = subarray_hash(nums1), subarray_hash(nums2)

        for hashh, length  in hash1:
            if (hashh, length) in hash2:
                max_len = max(max_len, length)
        
        return max_len
        
