class Solution(object):
    def maxDistance(self, position, m):
        """
        :type position: List[int]
        :type m: int
        :rtype: int
        """
        position.sort()
        n = len(position)
        low = 1
        high = position[-1] - position[0]

        def is_enough(mid):
            count = 1
            last = position[0]
            for i in range(1, n):
                if position[i] - last >= mid:
                    count += 1
                    last = position[i]
            return count >= m

        while low <= high:
            mid = (low + high) // 2
            if is_enough(mid):
                low = mid + 1
            else:
                high = mid - 1

        return high   