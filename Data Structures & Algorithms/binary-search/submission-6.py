class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums) - 1

        if len(nums) == 0:
            return -1

        while left <= right:
            mid = (left + right) // 2
            nb = nums[mid]

            if nb > target:
                right = mid - 1
            elif nb < target:
                left = mid + 1
            else:
                return mid
        
        return -1