
class Solution:
    def replaceDigits(self, s: str) -> str:
        ch = list(s)

        for i in range(1, len(ch), 2):
            ch[i] = chr(ord(ch[i - 1]) + int(ch[i]))

        return "".join(ch)
