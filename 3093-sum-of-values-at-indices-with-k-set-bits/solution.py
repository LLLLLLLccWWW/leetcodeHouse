class Solution:
    def sumIndicesWithKSetBits(self, nums: List[int], k: int) -> int:
        n = len(nums)
        # 擁有 k 個 1 的最小整數為 (1 << k) - 1；若已超過最大索引則不可能存在
        if ((1 << k) - 1) >= n:
            return 0

        total = 0
        for i,val in enumerate(nums):
            if i.bit_count() == k:
                total += val
        return total
