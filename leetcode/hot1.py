from typing import List

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        idx  =  {}
        for i,x in enumerate(nums):
            if target-x in idx:
                return [i,idx[target-x]]
            idx[x] = i

        return[]
    
if __name__ == "__main__":
    s = Solution()
    print(s.twoSum([2, 7, 11, 15], 9))  # Output: [1, 0]
    print(s.twoSum([3, 2, 4], 6))       # Output: [2, 1]
    print(s.twoSum([3, 3], 6))          # Output: [1, 0]
    print(s.twoSum([1, 2, 3], 5))       # Output: []