class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        A, B = (nums1, nums2) if len(nums1) <= len(nums2) else (nums2, nums1)
        m, n = len(A), len(B)
        lo, hi, half = 0, m, (m + n + 1) // 2

        while lo <= hi:
            i = (lo + hi) // 2          # elements taken from A
            j = half - i                # elements needed from B

            aL = A[i-1] if i > 0 else float("-inf")
            aR = A[i]   if i < m else float("inf")
            bL = B[j-1] if j > 0 else float("-inf")
            bR = B[j]   if j < n else float("inf")

            if aL <= bR and bL <= aR:            # valid cut
                if (m + n) % 2:
                    return float(max(aL, bL))
                return (max(aL, bL) + min(aR, bR)) / 2
            elif aL > bR:                        # took too many from A
                hi = i - 1
            else:                                # took too few from A
                lo = i + 1
