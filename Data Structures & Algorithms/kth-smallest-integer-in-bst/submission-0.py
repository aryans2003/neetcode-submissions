class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        stack = []
        curr = root
        cnt = 0
        
        while stack or curr:
            # Step 1: Go all the way left
            while curr:
                stack.append(curr)
                curr = curr.left
            
            # Step 2: Visit node
            curr = stack.pop()
            cnt += 1
            
            # If kth smallest is found
            if cnt == k:
                return curr.val
            
            # Step 3: Go right after visiting
            curr = curr.right
