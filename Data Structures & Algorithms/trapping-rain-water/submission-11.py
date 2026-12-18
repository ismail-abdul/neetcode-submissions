class Solution:
    def trap(self, height: List[int]) -> int:
        return self.prefix(height)

    def prefix(self, height: List[int]) -> int:
        # Calculate prefixes for smallest left and right of a bar.
        left = [0] * len(height)
        right = [0] * len(height)
        n = len(height)
        total = 0

        for i in range(1, n, 1):
            if left[i-1] <= height[i-1]:
                left[i] = height[i-1]
            else:
                left[i] = left[i-1]
        
        for i in range (n-2, 0, -1):
            if height[i+1] >= right[i+1]:
                right[i] = height[i+1] 
            else:
                right[i] = right[i+1]

        for i in range(n):
            if left[i] == 0 or right[i] == 0:
                continue
            col = min(left[i], right[i]) - height[i]
            if col > 0:
                total += col
        return total
    """
    do more by doing less. 
    what about a world without algorithmic recommendation systems.
    what if you had to work to find what you want?
    """    
        
        