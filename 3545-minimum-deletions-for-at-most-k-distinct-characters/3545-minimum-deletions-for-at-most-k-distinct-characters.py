
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = [0] * 26

        for ch in s:
            freq[ord(ch) - ord('a')] += 1

        freq.sort()

        distinct = sum(1 for x in freq if x > 0)
        remove = distinct - k

        ans = 0

        for x in freq:
            if x > 0 and remove > 0:
                ans += x
                remove -= 1

        return ans
