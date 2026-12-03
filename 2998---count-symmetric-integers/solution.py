class Solution:
    def countSymmetricIntegers(self, low: int, high: int) -> int:
        count = 0

        # 1. 處理 2 位數區間 [10, 99]：對稱數嚴格等價於 11 的倍數，O(1) 閉式解
        l2 = max(low,10)
        r2 = min(high,99)
        if l2 <= r2:
            count += (r2 // 11) - ((l2 - 1) // 11)

        # 2. 處理 4 位數區間 [1000, 9999]：純整數拆解前兩位與後兩位之和
        l4 = max(low, 1000)
        r4 = min(high, 9999)
        for x in range(l4, r4 + 1):
            d1 = x // 1000
            d2 = (x // 100) % 10
            d3 = (x // 10) % 10
            d4 = x % 10
            if d1 + d2 == d3 + d4:
                count += 1


        return count
