# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def backtrack(node, minN, maxN):
            if not node:
                return True
            # The current node must be within bounds
            if node.val <= minN or node.val >= maxN:
                return False
            
            # Recurse on left and right subtrees with updated bounds
            return (backtrack(node.left, minN, node.val) and
                    backtrack(node.right, node.val, maxN))
        minN = -float('inf')
        maxN = float('inf')
        return backtrack(root, minN, maxN)
            