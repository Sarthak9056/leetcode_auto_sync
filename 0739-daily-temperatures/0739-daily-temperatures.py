class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        res = []
        n = len(temperatures)
        output = [0]*n
        for i,t in enumerate(temperatures):
            while res and temperatures[res[-1]] < t:
                j = res.pop()
                output[j] = i - j
            res.append(i)
        return output