class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        res = [nums[0]]
        for i in range(1, len(nums)):
            res.append(res[-1] + nums[i])
        return res