class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:
        res,temp=[],[]
        def cal_xor(arr):
            s=0
            for a in arr:
                s = s^a
            return s
        
        total=0
        def sumXor(index,temp):
            print(temp)
            if index==len(nums):
                #res.append(temp[:])
                return
            
          
            temp.append(nums[index])
            res.append(temp[:])
            sumXor(index+1,temp)
            temp.pop()

            sumXor(index+1,temp)

        sumXor(0,[])

        for subsets in res:
            total += cal_xor(subsets)
        return total

