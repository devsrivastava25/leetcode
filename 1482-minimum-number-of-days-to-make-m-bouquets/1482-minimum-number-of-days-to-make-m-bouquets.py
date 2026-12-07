class Solution(object):
    def minDays(self, bloomDay, m, k):
        n = len(bloomDay)

        if m * k > n:
            return -1

        def can_make(days):
            bouquets = 0
            consecutive = 0
            for i in range(n):
                if bloomDay[i] <= days:
                    consecutive += 1
                    if consecutive == k:
                        bouquets += 1
                        consecutive = 0
                else:
                    consecutive = 0
            return bouquets >= m

        low, high = 1, max(bloomDay)

        while low < high:
            mid = (low + high) // 2
            if can_make(mid):
                high = mid
            else:
                low = mid + 1

        return low   