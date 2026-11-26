class Solution:
    def maximumNumberOfStringPairs(self, words: List[str]) -> int:
        seen_mask = 0
        pairs = 0

        for w in words:
            c0 = ord(w[0]) - 97
            c1 = ord(w[1]) - 97
            rev_id = c1 * 26 + c0

            if (seen_mask >> rev_id) & 1:
                pairs += 1

            fwd_id = c0 * 26 + c1
            seen_mask |= 1 << fwd_id

        return pairs
