class Solution {
    public String kthDistinct(String[] arr, int k) {
        // Step 1: Count occurrences of each string
        Map<String, Integer> countMap = new HashMap<>();
        for (String s : arr) {
            countMap.put(s, countMap.getOrDefault(s, 0) + 1);
        }
        
        // Step 2: Find the k-th distinct string
        int distinctCount = 0;
        for (String s : arr) {
            if (countMap.get(s) == 1) { // If the string is distinct
                distinctCount++;
                if (distinctCount == k) {
                    return s; // Return the k-th distinct string
                }
            }
        }
        
        // Step 3: Return an empty string if there is no k-th distinct string
        return "";
    }
}