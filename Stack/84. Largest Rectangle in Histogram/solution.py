class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        
        stack = []
        maxHeight=0
        for i, h in enumerate(heights):
            start = i
            while stack and stack[-1][1]>h:
                start,height = stack.pop()
                maxHeight = max(maxHeight, height*(i-start))
            stack.append((start, h))

        for i, h in stack:
            maxHeight = max(maxHeight, h*(len(heights)-i))
        return maxHeight
