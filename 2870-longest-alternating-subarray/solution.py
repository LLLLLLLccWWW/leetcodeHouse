class Solution:
    def alternatingSubarray(self, nums: List[int]) -> int:
        max_len = -1
        curr_len = 1
        expected_diff = 1

        for i in range(1,len(nums)):
            diff = nums[i] - nums[i - 1]
            if curr_len > 1 and diff == expected_diff:
                curr_len += 1
                expected_diff = -expected_diff
            elif diff == 1:
                curr_len = 2
                expected_diff = -1
            else:
                curr_len = 1

            if curr_len > max_len:
                max_len = curr_len

        return max_len if max_len > 1 else -1
