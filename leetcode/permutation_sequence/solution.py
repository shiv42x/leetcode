class Solution:
    def getPermutation(self, n: int, k: int) -> str:
        numbers = [str(i) for i in range(1, n + 1)]
        fact = [1] * n
        for i in range(1, n):
            fact[i] = fact[i - 1] * i
        k -= 1
        ans = []
        for i in range(n - 1, -1, -1):
            idx = k // fact[i]
            ans.append(numbers.pop(idx))
            k %= fact[i]
        return "".join(ans)