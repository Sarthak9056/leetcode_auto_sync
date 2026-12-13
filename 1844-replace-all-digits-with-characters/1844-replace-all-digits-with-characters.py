class Solution:
    def replaceDigits(self, s: str) -> str:
        res = ''
        for i in s:
            if i.isdigit():
                pre = res[-1]
                res += chr(ord(pre) + int(i))
            else:
                res += i
        return res