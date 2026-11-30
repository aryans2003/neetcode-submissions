# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def recurse(node, min_val, max_val):
            if not node:
                print("True")
                return True
            if not min_val < node.val < max_val:
                print("min val", min_val)
                print("max val", max_val)
                print("node val", node.val)
                return False
            return recurse(node.left, min_val, node.val) and recurse(node.right, node.val, max_val)
        return recurse(root, -1000, 1000)