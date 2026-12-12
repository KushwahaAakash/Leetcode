
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        max1 = max2 = 0

        for num in nums:
            num = abs(num)

            if num > max1:
                max2 = max1
                max1 = num
            elif num > max2:
                max2 = num

        return max1 * max2 * 100000
