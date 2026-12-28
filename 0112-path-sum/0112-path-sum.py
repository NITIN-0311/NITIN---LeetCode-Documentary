# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: TreeNode | None, targetSum: int) -> bool:

        def toLeaf(node,total):
            if node and (not node.right) and (not node.left):
                return total + node.val == targetSum
            
            left , right = False, False

            if node.right:
                right = toLeaf(node.right,total + node.val)

            if node.left:
                left = toLeaf(node.left,total + node.val)
            
            return right or left
        
        if root is None:
            return False
        return toLeaf(root,0)
                

            
            
            
        return toLeaf(root,0)
            
        