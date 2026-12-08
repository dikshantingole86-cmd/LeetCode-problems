class Solution:
    def maxArea(self, height: list[int]) -> int:
        i = 0
        j=len(height)-1
        area = 0
        while(j>i):
            hmin = min(height[i],height[j])
            area = max(area,hmin*(j-i))
            if height[i]>height[j]:
                j-=1
            else:
                i+=1
        return area
