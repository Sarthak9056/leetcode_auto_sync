class Solution:
    def decodeString(self, s: str) -> str:
        res = ''
        num = 0
        st = []
        for i in s:
            if i.isdigit():
                num = num*10 + int(i)
            elif i == '[':
                st.append((res, num))
                res , num = '', 0
            elif i == ']':
                prev, k = st.pop()
                res = prev + res*k
            else:
                res += i
        return res

        