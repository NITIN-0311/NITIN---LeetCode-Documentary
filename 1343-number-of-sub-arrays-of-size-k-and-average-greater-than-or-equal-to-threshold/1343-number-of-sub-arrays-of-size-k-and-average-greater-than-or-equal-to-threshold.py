class Solution:
    def numOfSubarrays(self, arr: list[int], k: int, threshold: int) -> int:
        
        window = sum(arr[:k])
        count = 1 if window / k >= threshold else 0

        for right in range(k,len(arr)):
            window = window - arr[right-k] + arr[right]

            if window / k >= threshold:
                count += 1

        return count

        