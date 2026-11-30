class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n = len(heights)
        l = 0
        r = n - 1
        m = 0

        while l < r:
            d = r - l
            h = min(heights[l], heights[r])
            x = d * h
            m = max(m, x)
            if heights[l] < heights[r]:
                l = l + 1
            else:
                r = r - 1

        return m