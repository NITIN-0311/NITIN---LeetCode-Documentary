class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        h = Counter(s)
        min_heap = []
        heapq.heapify(min_heap)

        for char_key in h:
            heapq.heappush(min_heap,(h[char_key],char_key))
        deletions = 0
        while len(min_heap) > k:
            occurance, char = heapq.heappop(min_heap)
            deletions += occurance
        return deletions