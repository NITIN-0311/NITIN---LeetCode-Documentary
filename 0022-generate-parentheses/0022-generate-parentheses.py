class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        
        res=[]
        state=""
        m=n*2

        def backtrack(open,close,state):
            print(state)
            print(f"open = {open} close = {close}")
            if (open==0 and close==0):
                res.append(state)
                return 

            if (close == open):
                backtrack(open-1,close,(state+"("))
            elif close>open:
                backtrack(open,close-1,state+")")
                #state=state[:-1]
                if open!=0:
                    backtrack(open-1,close,state+"(")   
            else:
                backtrack(open,close-1,state+")")                
        backtrack(n,n,"")
        return res



            