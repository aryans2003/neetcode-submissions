# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        q = deque([root])
        output = []
        while q:
            levels = len(q)
            nodes_in_levels = []
            for i in range(levels):
                node = q.popleft()
                nodes_in_levels.append(node.val)
                # first left
                if node.left:
                    # nodes_in_levels.append(node.left.val)
                    q.append(node.left)
                if node.right:
                    # nodes_in_levels.append(node.right.val)
                    q.append(node.right)
            output.append(nodes_in_levels)
        return output