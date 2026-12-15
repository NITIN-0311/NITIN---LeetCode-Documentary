class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visited = set()
        count = 0
        m = len(grid)
        n = len(grid[0])

        directions = ((0,1), (1,0), (-1,0), (0,-1))

        def dfs(i,j):
            print('dfs')
            if (m,n) in visited:
                return

            visited.add((i,j))

            for x,y in directions:
                x = i + x
                y = j + y

                if 0 <= x < m and 0 <= y < n and grid[x][y] == '1':
                    if (x,y) not in visited:
                        dfs(x,y)

        for i in range(m):
            for j in range(n):
                if grid[i][j] == '1' and (i,j) not in visited:
                    print('call')
                    dfs(i,j)
                    count += 1
        return count