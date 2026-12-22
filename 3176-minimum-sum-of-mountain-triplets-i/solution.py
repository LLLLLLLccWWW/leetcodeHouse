class Solution:
    def minimumSum(self, nums: List[int]) -> int:
        n = len(nums)
        # suffix[i] 儲存 nums[i:] 的最小值
        suffix = [0] * n
        suffix[-1] = nums[-1]
        for i in range(n - 2,-1,-1):
            suffix[i] = min(suffix[i + 1],nums[i])

        ans = float('inf')
        pre_min = nums[0]
        for j in range(1,n - 1):
            if pre_min < nums[j] and suffix[j + 1] < nums[j]:
                total = pre_min + nums[j] + suffix[j + 1]
                if total < ans:
                    ans = total
            if nums[j] < pre_min:
                pre_min = nums[j]

        return ans if ans != float('inf') else -1
