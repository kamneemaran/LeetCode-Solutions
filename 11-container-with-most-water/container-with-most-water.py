class Solution(object):
    def maxArea(self, height):
        l = 0
        r = len(height) - 1
        maxarea = 0
        
        while (l < r):
            maxarea = max(maxarea, min(height[l], height[r])* (r-l))
            if height[l] < height[r]:
                l = l + 1
            else:
                r = r - 1
        return maxarea
        