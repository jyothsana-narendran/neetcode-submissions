class Solution:
    def maxArea(self, heights: List[int]) -> int:
        largest_area = 0
        l, r = 0, len(heights) - 1
        while l < r:
            area = min(heights[l], heights[r]) * (r - l)
            if largest_area < area:
                largest_area = area
            if heights[l] < heights[r]:
                l += 1
            else: 
                r -= 1
        return largest_area 
