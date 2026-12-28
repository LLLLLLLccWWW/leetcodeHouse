class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:
        n = len(grid)
        m = n * n

        expected_sum = m * (m + 1) // 2
        expected_sq_sum = m * (m + 1) * (2 * m + 1) // 6

        actual_sum = 0
        actual_sq_sum = 0

        for row in grid:
            for val in row:
                actual_sum += val
                actual_sq_sum += val * val

        # d1 = a - b, d2 = a^2 - b^2 = (a - b)(a + b)
        d1 = actual_sum - expected_sum
        d2 = actual_sq_sum - expected_sq_sum
        sum_ab = d2 // d1

        a = (sum_ab + d1) // 2
        b = (sum_ab - d1) // 2
        return [a, b]
