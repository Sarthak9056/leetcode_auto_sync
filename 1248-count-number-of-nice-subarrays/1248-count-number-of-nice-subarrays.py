class Solution:
    def numberOfSubarrays(self, nums: list[int], k: int) -> int:
        def atMost(k):
            if k < 0:                       # nothing has <= -1 odds
                return 0
            left = 0
            odds = 0
            total = 0
            for right, x in enumerate(nums):
                if x % 2 == 1:
                    odds += 1
                while odds > k:             # invalid -> shrink
                    if nums[left] % 2 == 1:
                        odds -= 1
                    left += 1
                total += right - left + 1   # subarrays ending at `right`
            return total
        return atMost(k) - atMost(k - 1)
