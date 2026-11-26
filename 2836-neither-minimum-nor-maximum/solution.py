class Solution:
    def findNonMinOrMax(self, nums: List[int]) -> int:
        if len(nums) < 3:
            return -1

        a,b,c = nums[0],nums[1],nums[2]
        if a > b:
            a,b = b,a

        if b > c:
            b,c = c,b

        if a > b:
            a,b = b,a

        return b
