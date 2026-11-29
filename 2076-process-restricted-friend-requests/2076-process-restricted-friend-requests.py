class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        parent = list(range(n))
        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        ans = []
        for u, v in requests:
            ru = find(u)
            rv = find(v)
            if ru == rv:
                ans.append(True)
                continue
            ok = True
            for x, y in restrictions:
                rx = find(x)
                ry = find(y)
                if (rx == ru and ry == rv) or (rx == rv and ry == ru):
                    ok = False
                    break
            if ok:
                parent[rv] = ru
                ans.append(True)
            else:
                ans.append(False)
        return ans