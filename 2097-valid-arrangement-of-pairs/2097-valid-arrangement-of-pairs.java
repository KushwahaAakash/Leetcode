class Solution {
    Map<Integer, List<Integer>> graph = new HashMap<>();
    List<Integer> path = new ArrayList<>();

    public int[][] validArrangement(int[][] pairs) {

        Map<Integer, Integer> degree = new HashMap<>();

        // Build graph and calculate degrees
        for (int[] p : pairs) {
            graph.computeIfAbsent(p[0], k -> new ArrayList<>()).add(p[1]);

            degree.put(p[0], degree.getOrDefault(p[0], 0) + 1);
            degree.put(p[1], degree.getOrDefault(p[1], 0) - 1);
        }

        // Find starting node
        int start = pairs[0][0];

        for (int node : degree.keySet()) {
            if (degree.get(node) == 1) {
                start = node;
                break;
            }
        }

        // Find Eulerian path
        dfs(start);

        // Construct answer in reverse order
        int n = pairs.length;
        int[][] ans = new int[n][2];

        for (int i = 0; i < n; i++) {
            ans[i][0] = path.get(n - i);
            ans[i][1] = path.get(n - i - 1);
        }

        return ans;
    }

    private void dfs(int node) {

        List<Integer> edges = graph.get(node);

        while (edges != null && !edges.isEmpty()) {
            int next = edges.remove(edges.size() - 1);
            dfs(next);
        }

        path.add(node);
    }
}