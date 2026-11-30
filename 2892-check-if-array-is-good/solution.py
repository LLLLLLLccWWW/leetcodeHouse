class Solution:
    def isGood(self, nums: List[int]) -> bool:
        n = len(nums) - 1
        if n < 1:
            return False
        nums.sort()
        for i,val in enumerate(nums):
            expected = i + 1 if i < n else n
            if val != expected:
                return False
        return True
