class Solution:
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        fleet = 0
        slowest = 0.0
        for p,s in sorted(zip(position, speed), reverse = True):
            t = (target - p)/s
            if t > slowest:
                fleet += 1
                slowest = t
        return fleet