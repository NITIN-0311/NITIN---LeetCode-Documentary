class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        triangle = [[1]]

        for row in range(1,numRows):
            column = [0] * (row+1)
            for col in range(row+1):
                if col == 0 or col == row:
                    column[col] = 1
                else:
                    column[col] = triangle[row-1][col] + triangle[row-1][col-1]
            triangle.append(column)
        
        return triangle
                
        