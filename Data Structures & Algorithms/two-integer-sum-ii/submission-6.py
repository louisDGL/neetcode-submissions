class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left = 0
        right = len(numbers) - 1

        while left <= right:
            nb = numbers[left] + numbers[right]
            if nb == target:
                return [left + 1, right + 1]
            elif nb < target:
                left += 1
            elif nb > target:
                right -= 1
        return -1