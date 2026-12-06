class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        graph = {}
        deg = {}
        for u, v in pairs:
            if u not in graph:
                graph[u] = []
            graph[u].append(v)
            deg[u] = deg.get(u, 0) + 1
            deg[v] = deg.get(v, 0) - 1
        start = pairs[0][0]
        for node in deg:
            if deg[node] == 1:
                start = node
                break
        stack = [start]
        path = []
        while stack:
            curr = stack[-1]
            if curr in graph and graph[curr]:
                stack.append(graph[curr].pop())
            else:
                path.append(stack.pop())
        path.reverse()
        ans = []
        for i in range(len(path) - 1):
            ans.append([path[i], path[i + 1]])
        return ans