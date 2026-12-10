class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        row_size = len(grid)
        col_size = len(grid[0])
        directions = [(0,1),(1,0),(-1,0),(0,-1)]
        visited = set()

        lands = []
        islands = 0

        for r in range(row_size):
            for c in range(col_size):
                if grid[r][c] == '1':
                    lands.append((r,c))
        
        def BFS(r,c):
            q = deque([[r,c]])
            visited.add((r,c))
            print('r ',r, ' c ',c)
            while q:
                print('queue ',q)
                sr, sc = q.popleft()

                for m,n in directions:
                    m = sr + m
                    n = sc + n
                    
                    if 0 <= m < row_size and 0 <= n < col_size:
                        if grid[m][n] == '1' and (m,n) not in visited:
                            visited.add((m,n))
                            q.append((m,n))
            return 
            
        for r,c in lands:
            if (r,c) not in visited:
                visited.add((r,c)) 
                BFS(r,c)
                islands += 1

        return islands