class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        m = len(s)
        n = len(t)

        left = [n + 1] * (m + 1)
        left[0] = 0
        j = 0
        for i in range(m):
            while j < n and t[j] != s[i]:
                j += 1
            if j < n:
                left[i + 1] = j + 1
                j += 1
            else:
                break

        if left[m] <= n:
            return True

        right = [-1] * (m + 1)
        right[m] = n
        j = n - 1
        for i in range(m - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j >= 0:
                right[i] = j
                j -= 1
            else:
                break

        for i in range(m):
            if left[i] < right[i + 1]:
                return True

        return False