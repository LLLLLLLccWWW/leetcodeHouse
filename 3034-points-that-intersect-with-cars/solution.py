class Solution:
    def numberOfPoints(self, nums: List[List[int]]) -> int:
        covered = 0
        for start,end in nums:
            # 產生長度為 (end - start + 1) 的連續 1 遮罩並左移至 start 位置
            covered |= ((1 << (end - start + 1)) - 1) << start
        return covered.bit_count()
