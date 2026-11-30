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
        output = []
        q = deque([root])
        while q:
            levels = len(q)
            level_nodes = []
            for i in range(levels):
                node = q.popleft()
                level_nodes.append(node.val)
                if node.left:
                    # level_nodes.append(node.left.val)
                    q.append(node.left)
                if node.right:
                    # level_nodes.append(node.right.val)
                    q.append(node.right)
            output.append(level_nodes)
        return output