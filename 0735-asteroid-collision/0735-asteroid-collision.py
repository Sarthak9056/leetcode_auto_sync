class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        stack = []
        for a in asteroids:
            alive = True
            while alive and stack and a < 0 < stack[-1]:
                if stack[-1] < -a:      # stack top is smaller → it dies, keep fighting
                    stack.pop()
                elif stack[-1] == -a:   # equal → both die
                    stack.pop()
                    alive = False
                else:                   # stack top is bigger → the newcomer dies
                    alive = False
            if alive:
                stack.append(a)
        return stack
