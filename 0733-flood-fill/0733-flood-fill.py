class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        m, n = len(image), len(image[0])
        directions = [(-1,0), (0,-1), (0,1), (1,0)]
        visited = set()

        def fillByLevel(sr, sc):
            queue = deque([[sr,sc]])
            visited.add(tuple((sr,sc)))
           
            while queue:
                pr, pc = queue.popleft()

                for r,c in directions:

                    if 0 <= pr+r < m and 0 <= pc+c < n and image[pr][pc] == image[pr+r][pc+c]:

                            if (pr+r, pc+c) not in visited:
                                visited.add(tuple((pr+r, pc+c)))
                                queue.append([pr+r, pc+c])
                                
                image[pr][pc] = color

        fillByLevel(sr, sc)

        return image

            

        