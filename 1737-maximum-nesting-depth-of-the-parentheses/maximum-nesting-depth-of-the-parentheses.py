class Solution:
    def maxDepth(self, s: str) -> int:
        depth = 0
        maxd = 0

        for c in s:
            if c == ")":
                depth -= 1
            if c == "(":
                depth += 1
            
            if depth > maxd:
                maxd = depth
        return maxd
        