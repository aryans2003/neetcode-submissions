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
        curr = root
        queue = deque([root])
        while queue:
            level_size = len(queue)
            level_nodes = []
            for _ in range(level_size):
                process = queue.popleft()
                level_nodes.append(process.val)
                if process.left:
                    queue.append(process.left)
                if process.right:
                    queue.append(process.right)
            output.append(level_nodes)
        return output