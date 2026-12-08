class Solution:
    def minimumAverageDifference(self, nums):
        n = len(nums)
        total = sum(nums)

        prefix = 0
        minDiff = float('inf')
        ans = 0

        for i in range(n):
            prefix += nums[i]

            leftAvg = prefix // (i + 1)

            rightAvg = 0

            if i != n - 1:
                rightAvg = (total - prefix) // (n - i - 1)

            diff = abs(leftAvg - rightAvg)

            if diff < minDiff:
                minDiff = diff
                ans = i

        return ans