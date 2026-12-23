class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left = 0 
        right = len(numbers) - 1

        while left < right:
            if numbers[left] + numbers[right] == target:
                return [left + 1,right + 1]
            total = numbers[left] + numbers[right]
            if total < target:
                left += 1
            else:
                right -= 1