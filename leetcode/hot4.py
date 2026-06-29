from typing import List

class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        left = 0
        right = 0
        m = len(nums)

        while right < m:
            if nums[right]==0:
                right+=1
                continue
            nums[left] , nums[right] = nums[right],nums[left]
            left+=1
            right+=1
        
if __name__ == "__main__":
    s = Solution()
    nums1 = [0, 1, 0, 3, 12]
    s.moveZeroes(nums1)
    print(nums1)  # Output: [1, 3, 12, 0, 0]

    nums2 = [0]
    s.moveZeroes(nums2)
    print(nums2)  # Output: [0]

    nums3 = [1, 2, 3]
    s.moveZeroes(nums3)
    print(nums3)  # Output: [1, 2, 3]

    nums4 = [0, 0, 0]
    s.moveZeroes(nums4)
    print(nums4)  # Output: [0, 0, 0]

    nums5 = [4, 2, 4, 0, 0, 3, 0, 5, 1, 0]
    s.moveZeroes(nums5)
    print(nums5)  # Output: [4, 2, 4, 3, 5, 1, 0, 0, 0, 0]