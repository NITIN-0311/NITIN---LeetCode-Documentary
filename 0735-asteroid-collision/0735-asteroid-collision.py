class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        '''
        [10,-1]
        [10,-1,20]
        [-1,-100,10,20]
        [-1,-100,10,200]
        [1,2,3,4,-5]
        [[0,1],[1,-2],[1,3]]
        '''
        
        left = []
        right = []
        for i, ast in enumerate(asteroids):
            if ast < 0:
                ast = abs(ast)
                while right and right[-1][1] < ast:
                    right.pop()
                if right:
                    if right[-1][1] == ast:
                        right.pop()
                else:
                    left.append([i,-ast])
            else:
                right.append([i,ast])    
        
        res = left + right
        res.sort(key = lambda x: x[0])
        return [ast for _ , ast in res]



                
                
        

            
                


