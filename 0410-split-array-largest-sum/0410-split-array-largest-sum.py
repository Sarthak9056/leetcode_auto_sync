class Solution:
    def splitArray(self, nums: list[int], k: int) -> int:
        def pieces(limit):
            count, cur = 1, 0
            for x in nums:
                if cur + x > limit:
                    count += 1
                    cur = x
                else:
                    cur += x
            return count

        lo, hi = max(nums), sum(nums)
        while lo < hi:
            mid = (lo + hi) // 2
            if pieces(mid) <= k:
                hi = mid          # feasible → maybe smaller works
            else:
                lo = mid + 1
        return lo
