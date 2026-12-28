class Solution:
    def countTestedDevices(self, batteryPercentages: List[int]) -> int:
        tested = 0
        for p in batteryPercentages:
            if p > tested:
                tested += 1
            
        return tested
