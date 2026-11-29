
class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        parent = list(range(n))
        size = [1] * n

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a, b):
            if size[a] < size[b]:
                a, b = b, a

            parent[b] = a
            size[a] += size[b]

        ans = []

        for u, v in requests:
            ru = find(u)
            rv = find(v)

            if ru == rv:
                ans.append(True)
                continue

            valid = True

            for x, y in restrictions:
                a = find(x)
                b = find(y)

                if (a == ru and b == rv) or (a == rv and b == ru):
                    valid = False
                    break

            if valid:
                union(ru, rv)
                ans.append(True)
            else:
                ans.append(False)

        return ans
