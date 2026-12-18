class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        small, big = sorted([nums1, nums2], key=lambda x: len(x), reverse=False)
        total = len(small) + len(big)
        half = total // 2
        l, r = 0, len(small) - 1

        while True:
            i = (l + r) // 2  # ptr for end of left partition in small
            j = half - i - 2  # ptr for B

            small_l = small[i] if i >= 0 else float("-infinity")
            small_r = small[i + 1] if (i + 1) < len(small) else float("infinity")
            big_l = big[j] if j >= 0 else float("-infinity")
            big_r = big[j+1] if (j+1) < len(big) else float("infinity")

            # perfect partition
            if small_l <= big_r and big_l <= small_r:
                # odd 
                if total % 2 == 1:
                    return min(small_r, big_r)
                # even
                return (max(small_l, big_l) + min(small_r, big_r)) / 2
            elif small_l > big_r:
                r = i - 1
            else:
                l = i + 1