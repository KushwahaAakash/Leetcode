import java.util.*;

class Solution {
    public int maxProfit(int n, int[][] edges, int[] score) {
        int[] pre = new int[n];

        for (int[] e : edges) {
            pre[e[1]] |= (1 << e[0]);
        }

        int size = 1 << n;
        long[] dp = new long[size];

        Arrays.fill(dp, Long.MIN_VALUE);
        dp[0] = 0;

        for (int mask = 0; mask < size; mask++) {
            if (dp[mask] == Long.MIN_VALUE) {
                continue;
            }

            int pos = Integer.bitCount(mask) + 1;

            for (int i = 0; i < n; i++) {
                int bit = 1 << i;

                if ((mask & bit) == 0 &&
                    (pre[i] & mask) == pre[i]) {

                    int next = mask | bit;

                    long profit = dp[mask] + (long) score[i] * pos;

                    dp[next] = Math.max(dp[next], profit);
                }
            }
        }

        return (int) dp[size - 1];
    }
}