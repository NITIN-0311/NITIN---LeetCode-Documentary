class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        return math.comb(m+n-2,m-1)
        
        if m == 1 or n == 1:
            return 1
        directions = ((1,0), (0,1))
        count = 0

        q = deque([[0,0]])

        while q:
            r, c = q.popleft()

            for x,y in directions:
                x = r + x
                y = c + y

                if x < m and y < n:                    
                    if (x,y) == (m-1,n-1):
                        print('reach')
                        count += 1
                    else:
                        q.append((x,y))

        return count


        