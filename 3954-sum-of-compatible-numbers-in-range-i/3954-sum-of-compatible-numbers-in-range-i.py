class Solution:
    def sumOfGoodIntegers(self, n: int, k: int) -> int:
        s=0
        for start in range(max(1,(n-k)),(n+k)+1):
            if (n&start)==0 :
                s+=start
        return s