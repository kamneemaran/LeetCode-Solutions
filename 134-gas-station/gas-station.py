class Solution:
    def canCompleteCircuit(self, gas: list[int], cost: list[int]) -> int:
        n = len(gas)
        start = 0
        total = tank = 0

        for i in range(n):
            net = gas[i] - cost[i]
            total += net
            tank += net

            if tank < 0:
                start = i + 1
                tank = 0
        return start if total >= 0 else -1
        
                








        