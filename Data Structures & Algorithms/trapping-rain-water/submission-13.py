class Solution:
    def trap(self, height: List[int]) -> int:
        # two pointer version - find gaps - they exist when you get two barriers that create a puddle. 
        # but the issue with that is... you may get a "sub"-puddle before you reach a main puddle
        # so what you should do is... compute going from L to R and R to L
        # compute the L and R barriers for each column?
            # but this itself is kind of slow if done intuitively
            # to do it faster -> scan from L to R, keeping track of the largest barrier found so far
            # then repeat for R to L 
            # then use that to compute the total mass at each column 
                # (should be the min of the L & R barriers)
            # that should be O(n) solution (3 passes total)
            # but that still requires O(n) memory. if there was  way to do it with O(1) memory, that would be sick 
            
        l = 1
        r = len(height) - 2
        l_max = [0 for _ in height]
        r_max = [0 for _ in height]

        for i in range(1, len(height)):
            l_max[i] = max(l_max[i-1], height[i-1])
        for i in range(len(height)-2, -1, -1):
            r_max[i] = max(r_max[i+1], height[i+1])

        total = 0
        for i in range(len(height)):
            total += max(min(l_max[i], r_max[i]) - height[i], 0)
        
        return total

        pass
    def _trap(self, height: List[int]) -> int:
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
        
        