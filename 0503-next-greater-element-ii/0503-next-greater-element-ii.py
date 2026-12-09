class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        n = len(nums)
        res = [-1]*n
        st = []
        for i in range(2*n):
            x = nums[i%n]
            while st and x > nums[st[-1]]:
                res[st.pop()] = x
            if i < n:
                st.append(i)
        return res

