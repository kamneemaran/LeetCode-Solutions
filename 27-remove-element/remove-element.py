class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        left = 0
        n = len(nums)
        right = n - 1

        while left <= right:
            if nums[right] == val:
                right -= 1
            
            elif nums[left] == val:
                nums[left], nums[right] = nums[right], nums[left]
                left += 1
                right -= 1
            else:
                left += 1
        return left