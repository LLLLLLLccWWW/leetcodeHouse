class Solution:
    def distributeCandies(self, n: int, limit: int) -> int:
        def comb2(x:int) -> int:
            return x * (x - 1) // 2 if x >= 2 else 0

        L = limit + 1
        return (
            comb2(n + 2)
            - 3 * comb2(n - L + 2)
            + 3 * comb2(n - 2 * L + 2)
            - comb2(n - 3 * L + 2) 
        )
