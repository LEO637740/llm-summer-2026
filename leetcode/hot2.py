from typing import List
from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = defaultdict(list)        # 1. 补上 list
        for s in strs:
            temp = ''.join(sorted(s))
            d[temp].append(s)
        return list(d.values())   
    
if __name__ == "__main__":
    s = Solution()
    print(s.groupAnagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))  # Output: [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]
    print(s.groupAnagrams([""]))                                        # Output: [['']]
    print(s.groupAnagrams(["a"]))                                       # Output: [['a']]