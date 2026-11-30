class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # [1,4,3,2]
        # rate = 5
        # 1 + 1 + 1 + 1 = 4
        # rate = 2
        # 1 + 2 + 2 + 1 = 6
        low, high = 1, max(piles)
        while low < high:
            mid = low + (high - low) // 2
            print("Mid", mid)
            rate = 0
            for pile in piles:
                rate += math.ceil(pile / mid)
            print("rate", rate)
            if rate <= h:
                print("valid rate")
                # found a valid rate
                # keep checking for more
                high = mid
            else:
                low = mid + 1
        return low