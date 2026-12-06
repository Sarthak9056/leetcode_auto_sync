class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stack = []

        def div(a: int, b: int) -> int:          # truncate toward zero
            q = abs(a) // abs(b)
            return q if (a < 0) == (b < 0) else -q

        for t in tokens:
            if t in ("+", "-", "*", "/"):
                b = stack.pop()                  # order matters: b popped first
                a = stack.pop()
                if t == "+":   stack.append(a + b)
                elif t == "-": stack.append(a - b)
                elif t == "*": stack.append(a * b)
                else:          stack.append(div(a, b))
            else:
                stack.append(int(t))

        return stack[-1]
