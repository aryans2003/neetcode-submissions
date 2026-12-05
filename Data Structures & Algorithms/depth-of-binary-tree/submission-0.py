# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:

        maxLeftDepth = 0
        maxRightDepth = 0
        
        if not root:

            return 0

        if root.left:

            maxLeftDepth = max(maxLeftDepth, self.maxDepth(root.left))

        if root.right:

            maxRightDepth = max(maxRightDepth, self.maxDepth(root.right))

        return 1 + max(maxLeftDepth, maxRightDepth)