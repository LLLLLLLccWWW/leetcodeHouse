class Solution:
    def furthestDistanceFromOrigin(self, moves: str) -> int:
        net = 0
        wildcards = 0

        for ch in moves:
            if ch == "R":
                net += 1
            elif ch == "L":
                net -= 1
            else:
                wildcards += 1

        return (net if net >= 0 else -net) + wildcards
