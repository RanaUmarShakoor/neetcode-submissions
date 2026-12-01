# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if root is None:
            return True
        
        l = self.maxDepth(root.left)
        r = self.maxDepth(root.right)

        if abs(l - r) > 1:
            return False

        return self.isBalanced(root.left) and self.isBalanced(root.right)
    
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0
        
        l = self.maxDepth(root.left) + 1
        r = self.maxDepth(root.right) + 1

        return max(l, r)