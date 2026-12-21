class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n1 = len(s1)
        n2 = len(s2)
        seen = set()

        def dfs(i, j, diff):
            if i == n1 and j == n2:
                return diff == 0
            state = (i, j, diff)
            if state in seen:
                return False
            seen.add(state)

            if diff <= 0 and i < n1 and s1[i].isdigit():
                num = 0
                k = i
                while k < n1 and s1[k].isdigit():
                    num = num * 10 + int(s1[k])
                    k += 1
                    if dfs(k, j, diff + num):
                        return True
                return False

            if diff >= 0 and j < n2 and s2[j].isdigit():
                num = 0
                k = j
                while k < n2 and s2[k].isdigit():
                    num = num * 10 + int(s2[k])
                    k += 1
                    if dfs(i, k, diff - num):
                        return True
                return False

            if diff < 0 and i < n1:
                return dfs(i + 1, j, diff + 1)

            if diff > 0 and j < n2:
                return dfs(i, j + 1, diff - 1)

            if diff == 0 and i < n1 and j < n2:
                if s1[i] == s2[j]:
                    return dfs(i + 1, j + 1, 0)
            return False
        return dfs(0, 0, 0)