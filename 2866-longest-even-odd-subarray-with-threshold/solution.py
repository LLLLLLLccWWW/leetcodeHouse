class Solution:
    def longestAlternatingSubarray(self, nums: List[int], threshold: int) -> int:
        max_len = 0
        curr_len = 0
        prev = 0

        for x in nums:
            if x > threshold:
                curr_len = 0
            elif curr_len > 0 and ((prev ^ x) & 1):
                curr_len += 1
            else:
                curr_len = 1 if (x & 1) == 0 else 0

            prev = x
            if curr_len > max_len:
                max_len = curr_len

        return max_len
