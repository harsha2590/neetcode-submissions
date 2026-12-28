class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n=len(heights)
        left=0
        right=n-1
        max_area=float('-inf')
        while left<right:
            dist=right-left
            area=min(heights[left],heights[right])*dist
            max_area=max(area,max_area)
            if heights[left]<=heights[right]:
                left+=1
            else:
                right-=1
        return max_area


        