class Solution:
    def maxArea(self, height: List[int]) -> int:
        calcArea = lambda L,R: (R-L)*min(height[R], height[L])
        maximum = 0
        start,end = 0, len(height)-1

        while start < end:
            area = calcArea(start, end)
            # print(f"start: {start}, end: {end}, area: {area}")
            if area > maximum:
                maximum = area

            # move pointers
            if height[start] < height[end]:
                start += 1
            else:
                end -= 1
        
        return maximum