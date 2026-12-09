class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        altitude = [0] * (len(gain)+1)
        m = 0

        for i in range(len(gain)):
            altitude[i+1] = gain[i] + altitude[i]            
            m = max(m,altitude[i+1])
        return m