class Solution:
    # COPRIME_MASK[last] 的第 d 位為 1 表示 gcd(d, last) == 1 (1 <= d <= 9)
    _COPRIME_MASK = tuple(
        sum((1 << d) for d in range(1,10) if gcd(d,last) == 1)
        for last in range(10)
    )
    def countBeautifulPairs(self, nums: List[int]) -> int:
        first_count = [0] * 10
        pairs = 0

        for x in nums:
            last = x % 10
            mask = self._COPRIME_MASK[last]
            for d in range(1,10):
                if(mask >> d) & 1:
                    pairs += first_count[d]

            while x >= 10:
                x //= 10
            first_count[x] += 1

        return pairs
