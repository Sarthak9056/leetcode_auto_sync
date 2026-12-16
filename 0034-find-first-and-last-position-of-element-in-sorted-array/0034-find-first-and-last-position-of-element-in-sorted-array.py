class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        def bound(leftmost: bool) -> int:
            lo, hi, res = 0, len(nums) - 1, -1
            while lo <= hi:
                mid = (lo + hi) // 2
                if nums[mid] == target:
                    res = mid                       
                    if leftmost: hi = mid - 1       
                    else:        lo = mid + 1       
                elif nums[mid] < target:
                    lo = mid + 1
                else:
                    hi = mid - 1
            return res

        return [bound(True), bound(False)]
