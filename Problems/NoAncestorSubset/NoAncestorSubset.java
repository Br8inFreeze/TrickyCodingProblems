package Problems.NoAncestorSubset;

import java.util.*;

public class NoAncestorSubset {

    // Using a Map for memoization is more flexible than an array
    private Map<Integer, long[]> memo;
    private List<List<Integer>> adj;
    private long[] weights;

    public long solve(int treeNodes, List<Integer> treeFrom, List<Integer> treeTo, List<Integer> weight) {
        // ... (Setup for adj and weights remains the same) ...
        adj = new ArrayList<>();
        for (int i = 0; i <= treeNodes; i++) {
            adj.add(new ArrayList<>());
        }
        for (int i = 0; i < treeFrom.size(); i++) {
            adj.get(treeFrom.get(i)).add(treeTo.get(i));
        }
        weights = new long[treeNodes + 1];
        for (int i = 0; i < treeNodes; i++) {
            weights[i + 1] = weight.get(i);
        }

        // Initialize the memoization map
        memo = new HashMap<>();

        long[] result = dfs(1);
        return Math.max(result[0], result[1]);
    }

    private long[] dfs(int node) {
        // Use explicit get/put to avoid modifying the map inside computeIfAbsent during recursion
        long[] cached = memo.get(node);
        if (cached != null) {
            return cached;
        }

        long includeSum = weights[node];
        long excludeSum = 0;

        for (int child : adj.get(node)) {
            long[] childResult = dfs(child);
            includeSum += childResult[1];
            excludeSum += Math.max(childResult[0], childResult[1]);
        }

        long[] result = new long[]{includeSum, excludeSum};
        memo.put(node, result);
        return result;
    }

    // Main method for testing the example case.
    public static void main(String[] args) {
        NoAncestorSubset solution = new NoAncestorSubset();

        // Example Input
        int treeNodes = 3;
        List<Integer> treeFrom = Arrays.asList(1, 1);
        List<Integer> treeTo = Arrays.asList(2, 3);
        List<Integer> weight = Arrays.asList(2, 2, 1);

        long maxSum = solution.solve(treeNodes, treeFrom, treeTo, weight);

        System.out.println("The maximum sum of weights for a good subset is: " + maxSum);
        // Expected Output: The maximum sum of weights for a good subset is: 3
    }
}
