class Solution:
    def findKOr(self, nums: List[int], k: int) -> int:
        ans = 0
        # 取得最大值所需的位元長度，避免無謂掃描高位 0
        max_bits = max(nums).bit_length()

        for i in range(max_bits):
            cnt = 0
            mask = 1 << i
            for x in nums:
                if x & mask:
                    cnt += 1
                    if cnt >= k:
                        ans |= mask
                        break

        return ans
