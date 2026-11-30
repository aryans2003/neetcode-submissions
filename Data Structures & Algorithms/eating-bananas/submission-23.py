class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # [1,4,3,2], h = 9
        # eating rate 2 --> 1, 2, 2, 1 = 6
        # eating rate 1 --> 1, 4, 3, 2 = 10
        # divide the eating rate by the bananas in the pile, math.ceil
        # eating rate 4 --> 1 + 1 + 1 + 1 = 4
        # eating rate 5 --> 1 + 1 + 1 + 1 = 4
        low, high = 1, max(piles)
        while low <= high:
            mid = low + (high - low) // 2
            # print("Mid", mid)
            hrs = 0
            for i in range(len(piles)):
                hrs += math.ceil(piles[i] / mid)
            if hrs <= h:
                high = mid - 1
            else:
                low = mid + 1
        return low