class Solution:
    def secondHighest(self, s: str) -> int:
        digits = set()

        for ch in s:
            if ch.isdigit():
                digits.add(int(ch))

        first = -1
        second = -1

        for num in digits:
            if num > first:
                second = first
                first = num
            elif num > second:
                second = num

        return second