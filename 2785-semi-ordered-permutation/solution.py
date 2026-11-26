class Solution:
    def semiOrderedPermutation(self, nums: List[int]) -> int:
        n = len(nums)
        pos1 = posN = 0
        for i,val in enumerate(nums):
            if val == 1:
                pos1 = i
            elif val == n:
                posN = i

        return pos1 + (n - 1 - posN) - (1 if pos1 > posN else 0)  
