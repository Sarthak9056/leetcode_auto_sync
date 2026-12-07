class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        res = []
        best = 0
        for i,h in enumerate(heights + [0]):
            while res and heights[res[-1]] > h:
                height = heights[res.pop()]
                left = res[-1] if res else -1
                best = max(best , height * (i - left -1))
            res.append(i)
        return best
