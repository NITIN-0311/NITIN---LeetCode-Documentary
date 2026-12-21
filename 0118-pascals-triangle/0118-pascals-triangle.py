class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        triangle = [[1]]

        for row in range(1,numRows):
            column = [1] * (row+1)
            for col in range(1,row):
                column[col] = triangle[row-1][col] + triangle[row-1][col-1]
            triangle.append(column)
        
        return triangle
                
        