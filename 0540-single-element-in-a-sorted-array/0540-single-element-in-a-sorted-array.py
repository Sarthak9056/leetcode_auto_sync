class Solution:
    def singleNonDuplicate(self, nums: list[int]) -> int:
        lo, hi = 0, len(nums) - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if mid % 2:            # always look at the start of a pair
                mid -= 1
            if nums[mid] == nums[mid + 1]:
                lo = mid + 2       # pair intact → the single is further right
            else:
                hi = mid           # pair broken → the single is here or left
        return nums[lo]
