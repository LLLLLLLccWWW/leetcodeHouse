class Solution:
    def minimumRightShifts(self, nums: List[int]) -> int:
        n = len(nums)
        drops = 0
        pivot_idx = 0

        for i in range(1,n):
            if nums[i - 1] > nums[i]:
                drops += 1
                if drops > 1:
                    return -1
                pivot_idx = i
        if drops == 0:
            return 0

        return n - pivot_idx if nums[n - 1] < nums[0] else -1

