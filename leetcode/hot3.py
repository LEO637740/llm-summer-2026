from typing import List

class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        st = set(nums)
        m = len(nums)
        ans = 0
        for x in st:
            if x-1 in st: 
                continue
            y = x + 1
            while y in st:
                y+=1
            ans = max(ans,y-x)
        return ans
    
if __name__ == "__main__":
    s = Solution()
    print(s.longestConsecutive([100, 4, 200, 1, 3, 2]))  # Output: 4
    print(s.longestConsecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]))  # Output: 9
    print(s.longestConsecutive([]))  # Output: 0
    print(s.longestConsecutive([1]))  # Output: 1
    print(s.longestConsecutive([1,2,0,1]))  # Output: 3