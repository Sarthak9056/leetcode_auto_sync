class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {']':'[' , ')':'(' , '}':'{'}
        res = []
        for i in s:
            if i in '([{':
                res.append(i)
            else:
                if not res or res[-1] != pairs[i]:
                    return False
                res.pop()
        return not res