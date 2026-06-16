/**
 * @param {number[]} nums
 * @return {number[][]}
 */
var subsets = function(nums) {
    res=[]
    temp=[]
    function backtracking(index){

        if (index>=nums.length)
            return        
        
         

        temp.push(nums[index]);

        res.push([...temp]);

        backtracking(index+1);
        temp.pop();

        backtracking(index+1);

        
    }
    backtracking(0);
    res.push([])
    return res
};