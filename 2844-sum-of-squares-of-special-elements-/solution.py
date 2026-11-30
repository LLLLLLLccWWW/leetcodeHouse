class Solution:
    def sumOfSquares(self, nums: List[int]) -> int:
        n = len(nums)
        return sum(val * val for idx,val in enumerate(nums) if n % (idx + 1) == 0)
