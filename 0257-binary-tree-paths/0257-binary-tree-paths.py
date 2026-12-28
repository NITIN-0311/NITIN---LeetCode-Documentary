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
                res.append('->'.join(path[:]+[str(node.val)]))
                return
            
            if not node.right is None:
                explore(node.right,path + [str(node.val)])

            
            if not node.left is None:
                explore(node.left,path + [str(node.val)])

        explore(root,[])

        return res   
            
        