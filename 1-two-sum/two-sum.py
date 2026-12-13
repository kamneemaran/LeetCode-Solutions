class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        h = {}
        n = len(nums)
        rsult = []
        
        for i in range(0, n):
            elem = target - nums[i]
            if elem in h:
                rsult = [h[elem], i]
            else:
                h[nums[i]] = i
        
        return rsult
        
        
