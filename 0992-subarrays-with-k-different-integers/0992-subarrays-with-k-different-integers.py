class Solution:
    def subarraysWithKDistinct(self, nums: list[int], k: int) -> int:
        def atMost(k):
            if k < 0:
                return 0
            count = {}
            left = 0
            total = 0
            for right, x in enumerate(nums):
                count[x] = count.get(x, 0) + 1
                while len(count) > k:            # more than k distinct -> shrink
                    count[nums[left]] -= 1
                    if count[nums[left]] == 0:
                        del count[nums[left]]
                    left += 1
                total += right - left + 1        # subarrays ending at right
            return total
        return atMost(k) - atMost(k - 1)
