class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:

        mp = [[False] * 128 for _ in range(128)]

        for old, new in mappings:
            mp[ord(old)][ord(new)] = True

        n = len(s)
        m = len(sub)

        for i in range(n - m + 1):

            j = 0

            while j < m:
                a = ord(sub[j])
                b = ord(s[i + j])

                if a != b and not mp[a][b]:
                    break

                j += 1

            if j == m:
                return True

        return False