class Solution:
    def incremovableSubarrayCount(self, nums: List[int]) -> int:
        n = len(nums)
        # 1. 找出最長嚴格遞增前綴的最後一個索引 i
        i = 0
        while i < n - 1 and nums[i] < nums[i + 1]:
            i += 1

        # 特例：整個陣列本身已嚴格遞增，任意非空子陣列皆可移除
        if i == n - 1:
            return n * (n + 1) // 2

        # 2. 先計入「移除整個後綴」的情況：前綴結尾可選 -1, 0, ..., i，共 i + 2 種
        ans = i + 2

        # 3. 枚舉保留的後綴起點 j（由右向左，維護後綴嚴格遞增）
        j = n - 1
        while j == n - 1 or nums[j] < nums[j + 1]:
            while i >= 0 and nums[i] >= nums[j]:
                i -= 1
            ans += i + 2
            j -= 1
        
        return ans
