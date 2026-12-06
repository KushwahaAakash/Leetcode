class Solution:
    def validArrangement(self, pairs):
        from collections import defaultdict

        graph = defaultdict(list)
        degree = defaultdict(int)

        for u, v in pairs:
            graph[u].append(v)
            degree[u] += 1
            degree[v] -= 1

        start = pairs[0][0]

        for node in degree:
            if degree[node] == 1:
                start = node
                break

        path = []

        def dfs(node):
            while graph[node]:
                nxt = graph[node].pop()
                dfs(nxt)

            path.append(node)

        dfs(start)

        path.reverse()

        return [[path[i], path[i + 1]]
                for i in range(len(path) - 1)]