class Solution:
    def getPermutation(self, n: int, k: int) -> str:
        import math

        numbers = list(range(1, n + 1))
        result = []
        k -= 1

        for i in range(n, 0, -1):
            fact = math.factorial(i - 1)
            index = k // fact 

            result.append(str(numbers.pop(index)))
            k = k % fact

        return "".join(result)