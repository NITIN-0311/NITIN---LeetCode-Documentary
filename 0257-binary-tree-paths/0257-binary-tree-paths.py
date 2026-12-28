# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:

    def binaryTreePaths(self, root: TreeNode | None) -> list[str]:
        res = []
        def explore(node,path):
            nonlocal res

            if (node.left is None) and (node.right is None):
                path.append(str(node.val))
                res.append('->'.join(path[:]))
                path.pop()
                return
            
            if not node.right is None:
                path.append(str(node.val))
                explore(node.right,path)
                path.pop()

            
            if not node.left is None:
                path.append(str(node.val))
                explore(node.left,path)
                path.pop()

        explore(root,[])

        return res   
  
            
        