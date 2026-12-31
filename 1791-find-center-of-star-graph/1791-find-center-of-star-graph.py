class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        res = set((edges[0]))
        for edge in edges:
            res = res.intersection(set(edge))
        
        return list(res)[0]
        