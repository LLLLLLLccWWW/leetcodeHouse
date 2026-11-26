class Solution:
    def distanceTraveled(self, mainTank: int, additionalTank: int) -> int:
        transferred = min(additionalTank,(mainTank - 1) // 4)
        return (mainTank + transferred) * 10
