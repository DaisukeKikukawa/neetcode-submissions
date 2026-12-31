class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        seen = {}

        for i, number in enumerate(numbers):
            need = target - number 
            if need in seen:
                return [seen[need] + 1,i + 1]
            else:
                seen[number] = i