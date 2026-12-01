# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
            return self.good(root, None)
    
    def good(self, root: TreeNode, k:int) -> int:
        if root is None:
            return 0
        
        count = 0
        if k is None:
            count += 1
            k = root.val
        elif root.val >= k:
            count += 1
            k = root.val
        
        l = self.good(root.left, k)
        r = self.good(root.right, k)
        return count + l + r
        