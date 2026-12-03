from collections import deque

class Solution:
    def sortItems(self, n, m, group, beforeItems):

        # Step 1: Assign unique groups
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Step 2: Initialize graphs
        groupGraph = [[] for _ in range(m)]
        itemGraph = [[] for _ in range(n)]

        groupIndegree = [0] * m
        itemIndegree = [0] * n

        groupItems = [[] for _ in range(m)]

        for i in range(n):
            groupItems[group[i]].append(i)

        # Step 3: Build graphs
        for i in range(n):
            for prev in beforeItems[i]:

                if group[i] == group[prev]:
                    itemGraph[prev].append(i)
                    itemIndegree[i] += 1

                else:
                    groupGraph[group[prev]].append(group[i])
                    groupIndegree[group[i]] += 1

        # Step 4: Sort groups
        def topoSort(graph, indegree, nodes):

            q = deque()

            for node in nodes:
                if indegree[node] == 0:
                    q.append(node)

            order = []

            while q:
                node = q.popleft()
                order.append(node)

                for nxt in graph[node]:
                    indegree[nxt] -= 1

                    if indegree[nxt] == 0:
                        q.append(nxt)

            return order

        groupOrder = topoSort(
            groupGraph, groupIndegree, range(m)
        )

        if len(groupOrder) != m:
            return []

        # Step 5: Sort items within groups
        result = []

        for g in groupOrder:

            itemOrder = topoSort(
                itemGraph, itemIndegree, groupItems[g]
            )

            if len(itemOrder) != len(groupItems[g]):
                return []

            result.extend(itemOrder)

        return result