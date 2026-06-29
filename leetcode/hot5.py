from typing import List

class Solution:
    def maxArea(self, height: List[int]) -> int:
        l = 0
        r = len(height)-1
        ans = 0

        while l < r:
            ans  = max(ans,(r-l)*min(height[l],height[r]))
            if height[r] < height[l]:
                r-=1
            else:
                l+=1

        return ans
    

if __name__ == "__main__":
    s = Solution()
    print(s.maxArea([1, 8, 6, 2, 5, 4, 8, 3, 7]))  # Output: 49
    print(s.maxArea([1, 1]))                       # Output: 1
    print(s.maxArea([4, 3, 2, 1, 4]))              # Output: 16
    print(s.maxArea([1, 2, 1]))                    # Output: 2