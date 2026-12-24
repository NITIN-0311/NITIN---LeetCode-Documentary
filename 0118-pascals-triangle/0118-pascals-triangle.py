class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        dp = [[1]]

        for row in range(1,numRows):
            column = [1] * (row+1)
            for col in range(1,row):
                column[col] = dp[row-1][col] + dp[row-1][col-1]
            dp.append(column)
        
        return dp
                
        