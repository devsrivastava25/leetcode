class Solution(object):
    def searchMatrix(self, matrix, target):
        """
        :type matrix: List[List[int]]
        :type target: int
        :rtype: bool
        """
        m = len(matrix)
        n = len(matrix[0])
        lo, hi = 0, m * n - 1
        ans = -1

        while lo <= hi:
            mid = (lo + hi) // 2          
            row, col = mid // n, mid % n  

            if matrix[row][col] <= target:  
                ans = mid
                lo = mid + 1
            else:
                hi = mid - 1

        return ans != -1 and matrix[ans // n][ans % n] == target

