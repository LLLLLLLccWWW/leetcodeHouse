class Solution:
    def maximumStrongPairXor(self, nums: List[int]) -> int:
        nums.sort()
        n = len(nums)
        ans = 0

        for i in range(n):
            x = nums[i]
            limit = x * 2
            for j in range(i + 1, n):
                y = nums[j]
                if y > limit:
                    break
                val = x ^ y
                if val > ans:
                    ans = val

        return ans
