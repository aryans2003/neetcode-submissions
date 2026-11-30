class Solution:
    def search(self, nums: List[int], target: int) -> int:
        if len(nums) == 1:
            if nums[0] == target:
                return 0
            else:
                return -1
        elif len(nums) == 2:
            if nums[0] == target:
                return 0
            elif nums[len(nums) - 1] == target:
                return len(nums) - 1
            else:
                return -1
        # nums already sorted in ascending order
        # determine the middle index
        search_window = int(nums[0] + (nums[len(nums) - 1] - nums[0]) / 2)
        print(search_window)

        # if the target value matches the middle element, return index
        if nums[search_window] == target:
            print(search_window)
            return search_window
        
        if (search_window == 0):
            return -1

        # if target value < middle element...
        if nums[search_window] > target:
            print(">")
            print(nums[:search_window])
            return self.search(nums[:search_window], target)
        
        # if target value > middle element....
        if nums[search_window] < target:
            print("<")
            print(nums[search_window:])
            return self.search(nums[search_window:], target)
        
