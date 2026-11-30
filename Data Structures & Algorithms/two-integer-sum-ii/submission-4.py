class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left, right = 0, len(numbers) - 1
        while (left <= right):
            if (numbers[left] + numbers[right] == target):
                return [left + 1, right + 1] # 1-indexed
            elif (numbers[left] + numbers[right] > target):
                # sorted in non-decreasing --> increasing order
                # if sum is > target, we want less numbers
                right -= 1
            else:
                left += 1
        return -1