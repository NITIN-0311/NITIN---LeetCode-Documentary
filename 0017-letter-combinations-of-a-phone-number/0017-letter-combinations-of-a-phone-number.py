class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        """
        Why backtracking
            1.Generate combinations
        
        logic
            1.At each position in number, I've to
            choose character of following numbers

            2.Base case - When choosing the last 
            character of last number return it

            3.Append at reaching the character of 
            last number each time 
        """

        result=[]
        phone={
            2:['a','b','c'], 3:['d','e','f'], 4:['g','h','i'], 5:['j','k','l'],
            6:['m','n','o'], 7:['p','q','r','s'], 8:['t','u','v'], 9:['w','x','y','z']
        }
        print("test : ",phone[2])

        def explore(numPtr,charPtr,temp):
            
            if numPtr==len(digits):
                result.append(temp)
                return

            num=int(digits[numPtr])
            characters=phone[num]
            total_chars=len(characters)

            for charPtr in range(total_chars):
                chars=phone[num]
                temp = temp + chars[charPtr]
                explore(numPtr+1,charPtr,temp)
                temp=temp[:-1]


        explore(0,0,"")   
        return result


        