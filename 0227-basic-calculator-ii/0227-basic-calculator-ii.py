class Solution:
    def calculate(self, s: str) -> int:
        stack, num, op = [], 0, '+'
        for i, ch in enumerate(s):
            if ch.isdigit():
                num = num * 10 + int(ch)          # build multi-digit numbers
            if ch in '+-*/' or i == len(s) - 1:
                if op == '+':   stack.append(num)
                elif op == '-': stack.append(-num)
                elif op == '*': stack.append(stack.pop() * num)
                else:           stack.append(int(stack.pop() / num))  # truncate toward zero
                op, num = ch, 0
        return sum(stack)
