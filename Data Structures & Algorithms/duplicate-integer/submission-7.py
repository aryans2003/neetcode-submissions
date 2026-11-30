class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        duplicate_dict = {}
        for num in nums:
            if num in duplicate_dict:
                return True
            else:
                duplicate_dict[num] = 1
        return False
    # O(N) time complexity, N = len(nums)
    # O(N) space complexity, storing up to N entries