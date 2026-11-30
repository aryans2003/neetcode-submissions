class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # non-decreasing == increasing
        # [1,2,3,4]
        # [1,2]
        # [1,4] == 5 ( > 3) --> decrement the right pointer
        left = 0
        right = len(numbers) - 1
        while left <= right:
            two_sum = numbers[left] + numbers[right]
            if two_sum == target:
                return [left + 1, right + 1] #1-indexed
            elif two_sum > target:
                right -= 1
            elif two_sum < target:
                left += 1
        return False