class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        slow, fast = 0, 0
        # keep going until they intersect
        # but already intersect at beginning
        # First Loop - find intersection (slow and fast guaranteed to meet somewhere in the cycle)
        while(True):
            slow = nums[slow] # advance slow once
            fast = nums[nums[fast]] # advance fast twice
            if slow == fast: # if they equal
                break # break outta loop
            
        # Second Loop - To find the starting node, we initialize slow2 = 0 at the beginning
        # move both slow and slow2 one step
        # the node where they meet is the entrance to the cycle (duplicate number)
        slow2 = 0
        while(True):
            slow = nums[slow]
            slow2 = nums[slow2]
            if slow == slow2:
                return slow # both slow or slow2 have the duplicate number