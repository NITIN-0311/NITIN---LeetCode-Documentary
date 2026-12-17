# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        

        def bfs(r):
            visited = []
            que = deque([r])
            
            while que:
                root = que.popleft()

                if root:
                    visited.append(root.val)
                    que.append(root.left)
                    que.append(root.right)
                else:
                    visited.append(None)

            return visited
            
        return bfs(p) == bfs(q)