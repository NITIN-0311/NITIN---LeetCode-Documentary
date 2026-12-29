class Solution:
    def hammingWeight(self, n: int) -> int:
        binary = f'{n:b}'

        return binary.count('1')