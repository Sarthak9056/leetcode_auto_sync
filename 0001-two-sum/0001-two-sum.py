class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        pairs = {}
        for i, x in enumerate(nums):
            if target - x in pairs:
                return [pairs[target - x], i]
            pairs[x] = i
        