class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        num_index = {}
        for i, num in enumerate(nums):
            need = target - num

            if need in num_index:
                return [num_index[need],i]
            else:
                num_index[num] = i