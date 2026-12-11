# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:

        if not root:

            return True

        def getHeight(root: Optional[TreeNode]) -> int:

            subtree_left_height = 0
            subtree_right_height = 0

            if not root:

                return 0

            subtree_left_height = getHeight(root.left)
            subtree_right_height = getHeight(root.right)

            if subtree_left_height == -1 or subtree_right_height == -1:

                return -1 

            if abs(subtree_left_height - subtree_right_height) <= 1:

                return 1 + max(subtree_left_height, subtree_right_height)

            return -1

        return getHeight(root) != -1
