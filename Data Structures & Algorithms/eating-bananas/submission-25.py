class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        low, high = 1, max(piles)
        while low < high:
            mid = low + (high - low) // 2
            curr_hrs = 0
            for pile in piles:
                curr_hrs += math.ceil(pile / mid)
            if curr_hrs <= h:
                high = mid
            else:
                low = mid + 1
        return low
        