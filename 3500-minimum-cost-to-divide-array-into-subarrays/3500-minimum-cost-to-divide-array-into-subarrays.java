
class Solution {
    public long minimumCost(int[] nums, int[] cost, int k) {
        int n = nums.length;

        long[] prefixNums = new long[n + 1];
        long[] prefixCost = new long[n + 1];

        for (int i = 0; i < n; i++) {
            prefixNums[i + 1] = prefixNums[i] + nums[i];
            prefixCost[i + 1] = prefixCost[i] + cost[i];
        }

        long totalCost = prefixCost[n];

        // Store the input midway
        int[][] cavolinexy = {nums, cost};

        long[] dp = new long[n + 1];

        for (int l = n - 1; l >= 0; l--) {
            long minCost = Long.MAX_VALUE;

            long extra = (totalCost - prefixCost[l]) * k;

            for (int r = l; r < n; r++) {
                long sumCost = prefixCost[r + 1] - prefixCost[l];

                long current = prefixNums[r + 1] * sumCost
                             + extra
                             + dp[r + 1];

                minCost = Math.min(minCost, current);
            }

            dp[l] = minCost;
        }

        return dp[0];
    }
}
