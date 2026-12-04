class Solution:
    def maximumTripletValue(self, nums: List[int]) -> int:
        ans = 0
        max_diff = 0
        max_i = 0

        for x in nums:
            prod = max_diff * x
            if prod > ans:
                ans = prod

            diff = max_i - x
            if diff > max_diff:
                max_diff = diff

            if x > max_i:
                max_i = x

        return ans
