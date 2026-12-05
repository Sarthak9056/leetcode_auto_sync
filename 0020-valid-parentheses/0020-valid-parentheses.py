class Solution:
    def isValid(self, s: str) -> bool:
        v_par = {')':'(', ']':'[','}':'{'}
        point = []
        for char in s:
            if char in "([{":
                point.append(char)
            else:
                if not point or point[-1] != v_par[char]:
                    return False
                point.pop()
        return len(point) == 0

