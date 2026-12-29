from typing import List

class Solution:
    def buildArray(self, target: List[int], n: int) -> List[str]:
        result = []
        target_set = set(target)

        for i in range(1, target[-1] + 1):
            result.append("Push")
            if i not in target_set:
                result.append("Pop")

        return result