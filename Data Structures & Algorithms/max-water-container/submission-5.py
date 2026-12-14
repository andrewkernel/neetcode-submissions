class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights)-1
        area = 0

        while l < r:
            current = (r-l) * min(heights[l], heights[r])

            if heights[l] > heights[r]:
                r -= 1
            elif heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
            
            area = max(current, area)
        return area

        