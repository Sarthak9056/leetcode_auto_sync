class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        n1 = len(nums1)
        n2 = len(nums2)
        res = [-1]*n1
        for i in range(n1):
            z = nums1[i]
            for j in range(nums2.index(z)+1, n2):
                if nums2[j] > z:
                    res[i] = nums2[j]
                    break
        return res
            