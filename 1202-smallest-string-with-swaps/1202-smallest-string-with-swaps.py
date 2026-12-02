
class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent = list(range(n))
        size = [1] * n

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a, b):
            a = find(a)
            b = find(b)

            if a == b:
                return

            if size[a] < size[b]:
                a, b = b, a

            parent[b] = a
            size[a] += size[b]

        for a, b in pairs:
            union(a, b)

        groups = {}

        for i in range(n):
            root = find(i)

            if root not in groups:
                groups[root] = []

            groups[root].append(i)

        res = list(s)

        for indices in groups.values():
            chars = sorted(s[i] for i in indices)

            for i, ch in zip(indices, chars):
                res[i] = ch

        return ''.join(res)
