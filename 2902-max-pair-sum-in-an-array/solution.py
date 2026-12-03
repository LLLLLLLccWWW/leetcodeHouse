class Solution:
    def maxSum(self, nums: List[int]) -> int:
        max_by_digit = [-1] * 10
        ans = -1

        for x in nums:
            curr = x
            max_d = 0
            while curr > 0:
                d = curr % 10
                if d > max_d:
                    max_d = d
                    if max_d == 9:
                        break
                curr //= 10

            prev_max = max_by_digit[max_d]
            if prev_max != -1:
                pair_sum = prev_max + x
                if pair_sum > ans:
                    ans = pair_sum

            if x > prev_max:
                max_by_digit[max_d] = x

        return ans
