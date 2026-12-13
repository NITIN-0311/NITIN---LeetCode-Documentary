class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        freq = {}

        for n in nums:
            freq[n] = freq.get(n,0) + 1

        freq_values = list(freq.values())

        freq_values.sort(reverse=True) 
        res = []
        for freq_key in freq:
            if freq[freq_key] >= freq_values[k-1]:
                res.append(freq_key)
                if len(res) == k:
                    return res
        return []

        
        
        
        