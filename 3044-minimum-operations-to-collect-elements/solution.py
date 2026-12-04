class Solution:
    def minOperations(self, nums: List[int], k: int) -> int:
        target = ((1 << k) - 1) << 1
        seen = 0
        n = len(nums)

        for i in range(n - 1, -1, -1):
            v = nums[i]
            if v <= k:
                seen |= 1 << v
                if seen ==target:
                    return n - i

        return n
