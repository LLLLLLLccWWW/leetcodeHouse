class Solution:
    def lastVisitedIntegers(self, nums: List[int]) -> List[int]:
        seen: list[int] = []
        ans: list[int] = []
        k = 0

        for x in nums:
            if x != -1:
                seen.append(x)
                k = 0
            else:
                k += 1
                ans.append(seen[-k] if k <= len(seen) else -1)

        return ans
