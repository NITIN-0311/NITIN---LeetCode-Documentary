class Solution:
    def minInsertions(self, s: str) -> int:
        dp = [[0]*(len(s)+1) for _ in range(len(s)+1)]

        rev = s[::-1]
        m, n = len(s), len(rev)
        for i in range(1,m+1):
            for j in range(1, n+1):
                if s[i-1] == rev[j-1]:
                    dp[i][j] = 1 + dp[i-1][j-1]
                else:
                    dp[i][j] = max(dp[i-1][j],dp[i][j-1])
        print(dp[m][n])
        return m - dp[m][n]
        