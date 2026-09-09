class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        '''
            1.increasing order elements
            2.first k elements should be unique
        '''

        '''

        #[0,0,1,1,1,2,2,3,3,4]
        #[4,3,3,2,2,1,1,1,0,0]

        #[0,1,3,4]
        right_ptr=len(nums)-1
        left_ptr=0
        k=0
        nums.reverse()

        while right_ptr > left_ptr:

            while right_ptr > left_ptr and nums[right_ptr]==nums[right_ptr-1] :
                right_ptr-=1

            nums[right_ptr],nums[left_ptr] = nums[left_ptr],nums[right_ptr]            

            store = right_ptr

            while right_ptr-1 > left_ptr and nums[right_ptr]>nums[right_ptr-1]:
                nums[right_ptr],nums[right_ptr-1] = nums[right_ptr-1],nums[right_ptr]
                right_ptr-=1

            left_ptr += 1
            right_ptr = store-1

        print("nums ",nums)
        print("left ",left_ptr)
        print("right ",right_ptr)

        if len(nums) == 1:
            return 1

        if nums[left_ptr-1]<nums[left_ptr]:
            return left_ptr+1

        return left_ptr

        '''
        
        k=0

        i=0
        while i<len(nums):
            while i+1<len(nums) and nums[i]==nums[i+1]:
                i+=1
            nums[k]=nums[i]
            i+=1
            k+=1
        return k
            
             
            