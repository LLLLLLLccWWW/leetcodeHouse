class Solution:
    def isFascinating(self, n: int) -> bool:
        if n > 333:
            return False

        mask = 0
        for num in (n, n * 2,n * 3):
            while num > 0:
                digit = num % 10
                if digit == 0 or (mask & (1 << digit)):
                    return False
                mask |= 1 << digit
                num //= 10

        return True
