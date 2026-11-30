class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        sorted_nums = sorted(nums)
        output = []
        for i in range(len(sorted_nums)):
            if i != 0 and sorted_nums[i] == sorted_nums[i - 1]:
                continue
            l, r = (i + 1), len(sorted_nums) - 1
            while l < r:
                two_sum = sorted_nums[l] + sorted_nums[r]
                if two_sum + sorted_nums[i] == 0:
                    output.append([sorted_nums[l],sorted_nums[r],sorted_nums[i]])
                    l += 1
                    r -= 1
                    # Skip duplicate left values
                    while l < r and sorted_nums[l] == sorted_nums[l - 1]:
                        l += 1

                    # Skip duplicate right values
                    while l < r and sorted_nums[r] == sorted_nums[r + 1]:
                        r -= 1
                elif two_sum + sorted_nums[i] > 0:
                    r -= 1
                else:
                    l += 1
        return output
                    