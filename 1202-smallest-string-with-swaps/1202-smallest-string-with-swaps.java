
import java.util.*;

class Solution {
    int[] parent;
    int[] size;

    public String smallestStringWithSwaps(String s, List<List<Integer>> pairs) {
        int n = s.length();

        parent = new int[n];
        size = new int[n];

        for (int i = 0; i < n; i++) {
            parent[i] = i;
            size[i] = 1;
        }

        for (List<Integer> pair : pairs) {
            union(pair.get(0), pair.get(1));
        }

        HashMap<Integer, ArrayList<Integer>> groups = new HashMap<>();

        for (int i = 0; i < n; i++) {
            int root = find(i);

            groups.computeIfAbsent(root, k -> new ArrayList<>()).add(i);
        }

        char[] res = s.toCharArray();

        for (ArrayList<Integer> indices : groups.values()) {
            char[] chars = new char[indices.size()];

            for (int i = 0; i < indices.size(); i++) {
                chars[i] = s.charAt(indices.get(i));
            }

            Arrays.sort(chars);

            for (int i = 0; i < indices.size(); i++) {
                res[indices.get(i)] = chars[i];
            }
        }

        return new String(res);
    }

    private int find(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }

    private void union(int a, int b) {
        a = find(a);
        b = find(b);

        if (a == b) return;

        if (size[a] < size[b]) {
            int temp = a;
            a = b;
            b = temp;
        }

        parent[b] = a;
        size[a] += size[b];
    }
}
