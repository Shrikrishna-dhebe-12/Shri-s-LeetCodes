from typing import List

class Solution:
    def findPrefixScore(self, nums: List[int]) -> List[int]:
        ans = []
        mx = 0
        total = 0

        for num in nums:
            mx = max(mx, num)
            total += num + mx
            ans.append(total)

        return ans