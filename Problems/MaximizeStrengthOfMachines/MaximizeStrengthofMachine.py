from typing import List

class Solution:
    def maximizeStrengthOfMachines(self, n: int, m: int, machine_power: List[List[int]]) -> int:
        global_min_unit = float('inf')
        global_min_machine = -1
        min_twos = []
        for i, powers in enumerate(machine_power):
            powers.sort()
            if powers[0] < global_min_unit:
                global_min_unit = powers[0]
                global_min_machine = i
            min_twos.append(powers[0: 2])
        res = 0
        total_second_min = sum([y for x, y in min_twos])
        for x, y in min_twos:
            cur_sum = total_second_min - y + global_min_unit
            res = max(res, cur_sum)
        return res
    

n = 3
m = 2
power = [[1, 5], [4, 3], [2, 10]]
test = Solution()
output = test.maximizeStrengthOfMachines(n, m, power)
print(f"Input: n = {n}, m = {m}, machine_power = {[[1, 5], [4, 3], [2, 10]]}")
print(f"Calculated Max Strength: {output}")

# Another example
n2 = 2
m2 = 3
power2 = [[10, 20, 5], [1, 100, 2]]
output2 = test.maximizeStrengthOfMachines(n2, m2, power2)
print(f"\nInput: n = {n2}, m = {m2}, machine_power = {[[10, 20, 5], [1, 100, 2]]}")
print(f"Calculated Max Strength: {output2}") # Expected: min(1,2,5,10,20,100) + 10 = 1 + 10 = 11
