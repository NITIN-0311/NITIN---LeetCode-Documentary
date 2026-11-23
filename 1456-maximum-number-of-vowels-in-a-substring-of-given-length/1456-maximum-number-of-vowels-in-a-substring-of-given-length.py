class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        vowels = set(('a','e','i','o','u'))

        window = s[:k]
        count = 0
        for char in window:
            if char in vowels:
                count += 1

        max_count = count
   
        for right in range(k,len(s)):
            if s[right-k] in vowels:
                count -= 1 
            if s[right] in vowels:
                count += 1
            max_count = max(count, max_count)
        
        return max_count

            

        