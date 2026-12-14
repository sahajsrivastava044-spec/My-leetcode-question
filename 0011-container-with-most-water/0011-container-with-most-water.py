class Solution:
    def maxArea(self, height: list[int]) -> int:
        water = 0
        left = 0
        right = len(height)-1
        while left<=right:
            h = min(height[left],height[right])
            w = h*(right-left)
            water = max(water,w)
            if height[left]<height[right]:
                left+=1
            else:
                right-=1
        return water