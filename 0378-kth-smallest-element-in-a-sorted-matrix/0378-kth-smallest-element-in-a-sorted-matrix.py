class Solution:
    def kthSmallest(self, matrix: list[list[int]], k: int) -> int:
        n = len(matrix)
        lo, hi = matrix[0][0], matrix[-1][-1]

        while lo < hi:
            mid = (lo + hi) // 2

            count, i, j = 0, n - 1, 0        # staircase from bottom-left
            while i >= 0 and j < n:
                if matrix[i][j] <= mid:
                    count += i + 1           # this column's cells above are all smaller
                    j += 1
                else:
                    i -= 1

            if count < k:
                lo = mid + 1                 # not enough values ≤ mid
            else:
                hi = mid                     # k-th is at or below mid

        return lo
