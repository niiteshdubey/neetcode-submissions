class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        def time(k):
            time = 0
            for pile in piles:
                time += math.ceil(pile / k)
            print(f"k: {k}, time: {time}")
            return time
        
        minVal = max_pile = max(piles)
        
        # for k in range(1, max_pile):
        #     tm = time(k) 
        #     if tm <= h:
        #         minVal = min(minVal, k)
        # return minVal

        minVal = max(piles)
        l, r = 1, minVal

        while l <= r:
            mid = (l + r) // 2
            tm = time(mid)
            if tm <= h:
                minVal = min(minVal, mid)
                r = mid - 1
            else:
                l = mid + 1
        return minVal




            