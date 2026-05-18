class Solution(object):
    def findLHS(self, nums):
        """
        return longest subsequence
        """
        l,r=0,1
        h={}
        for n in nums:
            h[n]=h.get(n,0)+1
        
        h=dict(sorted(h.items()))
        m=0
        for key in h:
            if (key+1) in h:
                m=max(m,h[key]+h[key+1])
        return m


        