class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # double pointer method to scan array from both sides and check to see if sum equal to target
        l, r = 0, len(numbers) - 1
        # set left pointer to index 0, first elem
        # set right pointer to last elem (length - 1)
        while l < r:
            if (numbers[l] + numbers[r]) > target:
                r -= 1
            if (numbers[l] + numbers[r]) < target:
                l += 1
            elif (numbers[l] + numbers[r]) == target:
                return [l + 1, r + 1]
        return 0