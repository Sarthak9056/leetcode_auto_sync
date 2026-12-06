class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        res = []

        def backtrack(s: str, opened: int, closed: int) -> None:
            if len(s) == 2 * n:
                res.append(s)
                return
            if opened < n:                 # may still open a new group
                backtrack(s + "(", opened + 1, closed)
            if closed < opened:            # may close only if something is open
                backtrack(s + ")", opened, closed + 1)

        backtrack("", 0, 0)
        return res
