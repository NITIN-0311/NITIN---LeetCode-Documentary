class Solution:
    def decrypt(self, code: list[int], k: int) -> list[int]:
        res = []
        match k:
            case k if  k == 0:
                for i in range(len(code)):
                    res.append(0)

            case k if k > 0:
                right = k + 1
                window = sum(code[:k+1])

                for left in range(len(code)): 
                    window =  window - code[left] 
                    res.append(window)   
                    include = right%len(code)
                    window = window +  code[include] 
                    right += 1 

            case k if k < 0:
                right = len(code) - 1
                window = sum(code[len(code)+k:])

                for left in range(len(code)):
                    res.append(window)
                    window -= code[(left + k) % len(code)]
                    window += code[left]

        return res


        

        