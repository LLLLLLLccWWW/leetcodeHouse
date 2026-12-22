class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        n = len(nums)
        # 利用外層索引 i 作為時間戳記，免去每輪清空或重建 set 的開銷
        seen = [-1] * 101
        ans = 0

        for i in range(n):
            distinct = 0
            for j in range(i,n):
                x = nums[j]
                if seen[x] != i:
                    seen[x] = i
                    distinct += 1
                ans += distinct * distinct

        return ans
