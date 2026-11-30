class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # Givens: piles - int array
        # piles[i] = # of bananas in ith pile
        # int h = # of hours you have to eat all bananas
        # bananas-per-hour eating rate of k
        # each hour, you choose a pile and eat k bananas from that pile
        # if the pile has < k bananas, you may finish eating the pile
        # but you cannot eat from another pile in the same hour
        # return min(k) s.t. you can eat all bananas within h hours

        # [1, 4, 3, 2]
        # h = 9
        # eating rate of 2 --> eat bananas in 6 hours
        # 1 hour, 2 hours, 2 hours, 1 hour 
        # eating rate of 1 --> eat bananas in 10 hours
        # 1 hour, 4 hours, 3 hours, 2 hours 

        # [1, 2, 3, 4]
        # max value = 4
        # starting w/ 2
        # 1 hour, 1 hour, 2 hours, 2 hours

        # implement binary search
        # binary search requires sorted
        sorted_piles = sorted(piles)
        # create bounds for search range
        # instead of index bounds, we scan from 1 to max
        low, high = 1, sorted_piles[len(sorted_piles) - 1]
        # set variable for output to max value, which should be at last index
        # after sorting
        min_output = high # idk if i need this... lets see later

        while(low <= high):
            # get mid
            mid = low + (high - low) // 2
            # reset count = 0
            count = 0
            # scan entire array
            for i in range(len(sorted_piles)):
                # find time it takes to eat that pile
                # aggregate to count
                count += math.ceil(sorted_piles[i] / mid)
            # count is finished
            if count > h: # if greater than h... invalid
                # increase lower bound
                low = mid + 1
            elif count <= h: # if less than or equal to h... valid
                min_output = min(min_output, mid) # store min output
                # change bounds
                high = mid - 1
        return min_output






       