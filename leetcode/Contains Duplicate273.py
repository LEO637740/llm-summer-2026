from typing import List

class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        st = set()
        for temp in nums:
            if temp in st:
                return True
            st.add(temp)
        return False
            
if __name__ == "__main__":
    s = Solution()
    print(s.containsDuplicate([1, 2, 3, 4, 5]))  # Output: False
    print(s.containsDuplicate([1, 2, 3, 4, 1]))  # Output: True
    print(s.containsDuplicate([]))                # Output: False
    print(s.containsDuplicate([1]))               # Output: False
    print(s.containsDuplicate([1, 1]))            # Output: True1